// Rev B bench logger: Uno R3 / ATmega328P, 16 MHz ONLY.
// Experimental motion detector; never a drink-safety indicator.
// Binary serial at 250000 baud; see docs/data-format.md and tools/capture.py.
#include <Arduino.h>
#include <avr/interrupt.h>
#include <util/atomic.h>
#include <math.h>
#include "signal_processing.h"

#if !defined(__AVR_ATmega328P__) || F_CPU != 16000000UL
#error "This setup requires a 16 MHz ATmega328P Arduino Uno R3"
#endif

using namespace Acquisition;
constexpr uint8_t QUEUE_SIZE = 64;
struct Sample { uint32_t sequence; uint16_t raw; };
volatile Sample queue[QUEUE_SIZE];
volatile uint8_t queueHead = 0, queueTail = 0;
volatile uint32_t nextSequence = 0;
volatile uint16_t overruns = 0;
volatile bool discardPrime = true;
LightingNotch notch;
enum Phase : uint8_t { WARMUP, CALIBRATING, MONITORING };
Phase phase = WARMUP;
uint32_t phaseSamples = 0;
float baseline = 0.0f, sumSquaredDeviation = 0.0f;
float threshold = MIN_THRESHOLD_COUNTS;
bool recentHits[WINDOW_SAMPLES] = {};
uint8_t windowIndex = 0, hitCount = 0;
bool alarmLatched = false;
uint32_t expectedSequence = 0;
enum Flag : uint8_t {
  FLAG_WARMUP = 1, FLAG_CALIBRATING = 2, FLAG_ALARM = 4,
  FLAG_ADC_RAIL = 8, FLAG_OVERRUN = 16, FLAG_FILTER_RANGE = 32,
  FLAG_MAINS_50 = 64
};

ISR(ADC_vect) {
  const uint16_t raw = ADC;
  TIFR1 = _BV(OCF1B); // Clear trigger flag so the next compare creates an edge.
  if (discardPrime) { discardPrime = false; return; }
  PIND = _BV(PD7); // Toggle D7: 500 Hz square wave at 1000 samples/s.
  const uint32_t seq = nextSequence++;
  const uint8_t next = (queueHead + 1) & (QUEUE_SIZE - 1);
  if (next == queueTail) {
    if (overruns != UINT16_MAX) ++overruns;
    return;
  }
  queue[queueHead].sequence = seq;
  queue[queueHead].raw = raw;
  queueHead = next;
}

void startAcquisition() {
  const uint8_t saved = SREG;
  cli();
  // Timer1 CTC: 16 MHz / 64 / 250 = 1000 triggers/s; Timer0 is unchanged.
  TCCR1A = TCCR1B = TIMSK1 = 0;
  TCNT1 = 0;
  OCR1A = (F_CPU / 64UL / SAMPLE_RATE_HZ) - 1;
  OCR1B = OCR1A / 2;
  TIFR1 = _BV(OCF1B) | _BV(OCF1A) | _BV(TOV1);
  ADMUX = _BV(REFS0); // AVcc reference, ADC0/A0.
  ADCSRB = _BV(ADTS2) | _BV(ADTS0); // Timer1 Compare Match B.
  DIDR0 |= _BV(ADC0D);
  // ADC 125 kHz. First conversion primes the ADC and is discarded.
  ADCSRA = _BV(ADEN) | _BV(ADATE) | _BV(ADIE) | _BV(ADIF)
          | _BV(ADPS2) | _BV(ADPS1) | _BV(ADPS0) | _BV(ADSC);
  TCCR1B = _BV(WGM12) | _BV(CS11) | _BV(CS10);
  SREG = saved;
}

void restartSettling() {
  notch.reset(); phase = WARMUP; phaseSamples = 0;
  baseline = sumSquaredDeviation = 0.0f;
  hitCount = windowIndex = 0;
  for (uint8_t i = 0; i < WINDOW_SAMPLES; ++i) recentHits[i] = false;
  // Preserve any previously latched alarm until reset.
}

uint16_t crc16(const uint8_t* bytes, uint8_t count) {
  uint16_t crc = 0xFFFF;
  while (count--) {
    crc ^= uint16_t(*bytes++) << 8;
    for (uint8_t i = 0; i < 8; ++i) crc = (crc & 0x8000) ? (crc << 1) ^ 0x1021 : crc << 1;
  }
  return crc;
}
void put16(uint8_t* p, uint16_t value) { p[0] = value; p[1] = value >> 8; }

void sendFrame(const Sample& sample, float filtered, uint8_t flags, uint16_t lost) {
  uint8_t frame[16] = {0xAA, 0x55, 1, flags};
  if (DRINKWATCH_MAINS_HZ == 50) frame[3] |= FLAG_MAINS_50;
  for (uint8_t i = 0; i < 4; ++i) frame[4+i] = sample.sequence >> (8*i);
  put16(frame+8, sample.raw);
  float scaled = filtered * 16.0f;
  if (!isfinite(scaled) || scaled > 32767.0f || scaled < -32768.0f) {
    frame[3] |= FLAG_FILTER_RANGE;
    scaled = isfinite(scaled) ? constrain(scaled, -32768.0f, 32767.0f) : 0.0f;
  }
  put16(frame+10, uint16_t(int16_t(roundf(scaled))));
  put16(frame+12, lost);
  put16(frame+14, crc16(frame+2,12));
  // 16 kB/s at 250000 baud uses 64% of UART capacity. Never print text here.
  Serial.write(frame,sizeof(frame));
}

void setup() {
  pinMode(A0,INPUT); pinMode(LED_BUILTIN,OUTPUT);
  pinMode(7,OUTPUT); digitalWrite(7,LOW); // Scope timing output; leave unloaded.
  digitalWrite(LED_BUILTIN,LOW);
  Serial.begin(250000);
  startAcquisition();
}

void loop() {
  Sample sample;
  uint16_t lost;
  bool available = false;
  ATOMIC_BLOCK(ATOMIC_RESTORESTATE) {
    if (queueTail != queueHead) {
      sample.sequence = queue[queueTail].sequence;
      sample.raw = queue[queueTail].raw;
      queueTail = (queueTail+1) & (QUEUE_SIZE-1);
      available = true;
    }
    lost = overruns;
  }
  if (!available) return;
  if (sample.sequence != expectedSequence) restartSettling();
  expectedSequence = sample.sequence + 1;
  const float filtered = notch.process(float(sample.raw)-512.0f);
  const bool rail = sample.raw <= 20 || sample.raw >= 1003;
  uint8_t flags = (rail ? FLAG_ADC_RAIL : 0) | (lost ? FLAG_OVERRUN : 0);
  if (phase == WARMUP) {
    flags |= FLAG_WARMUP;
    if (++phaseSamples >= WARMUP_SAMPLES) { phase = CALIBRATING; phaseSamples = 0; }
  } else if (phase == CALIBRATING) {
    flags |= FLAG_CALIBRATING;
    if (rail) {
      phaseSamples = 0; baseline = sumSquaredDeviation = 0.0f;
    } else {
      ++phaseSamples;
      const float delta = filtered-baseline;
      baseline += delta/phaseSamples;
      sumSquaredDeviation += delta*(filtered-baseline);
      if (phaseSamples >= CALIBRATION_SAMPLES) {
        const float noise = sqrtf(sumSquaredDeviation/CALIBRATION_SAMPLES);
        threshold = max(MIN_THRESHOLD_COUNTS, NOISE_MULTIPLIER*noise);
        phase = MONITORING;
      }
    }
  } else if (!alarmLatched) {
    const bool hit = rail || fabsf(filtered-baseline) > threshold;
    hitCount -= recentHits[windowIndex];
    recentHits[windowIndex] = hit;
    hitCount += hit;
    windowIndex = (windowIndex+1) % WINDOW_SAMPLES;
    if (hitCount >= HITS_TO_ALERT) {
      alarmLatched = true; digitalWrite(LED_BUILTIN,HIGH);
    }
  }
  if (alarmLatched) flags |= FLAG_ALARM;
  sendFrame(sample,filtered,flags,lost);
}
