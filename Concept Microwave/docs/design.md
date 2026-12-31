# Rev B circuit design

Status: calculated prototype, not bench validated. The intended sensor is
**MDU2000 C933801, 10.587 GHz, 3.0 V**, operated continuously. This project is
a motion-sensing experiment; it is not a drink-safety or contamination detector.

## Requirements and acceptance targets

| Parameter | Design target / acceptance condition |
| --- | --- |
| Sensor supply | 3.0 V nominal; 2.85–3.15 V at the module |
| IF interface | Approximately 400-ohm source; high-impedance AC coupling; accommodate approximately +1 to +2 V IF DC |
| Analog midband gain | Approximately 70 dB; initial bench acceptance 69–71 dB |
| Overall -3 dB band | Approximately 3–80 Hz; initial acceptance 2.7–3.3 Hz and 72–88 Hz, including the selected digital notch |
| Lighting rejection | Target at least 60 dB digital suppression at 120 Hz for 60 Hz mains; selectable 100 Hz for 50 Hz mains |
| Acquisition | Timer-triggered 1,000 samples/s on a 16 MHz ATmega328P Uno R3 |
| Anti-alias rejection | Nominal >60 dB at 500 Hz relative to analog peak; measure and confirm adequate interference margin |
| Supply to amplifier board | Regulated 5 V, preferably within 4.75–5.25 V; common ground with Uno |

The bandwidth tolerance is a declared prototype acceptance window, not a
manufacturer guarantee. Component selection and measurements determine the
actual result. The notch is implemented after the ADC, as permitted by the
application note. The analog connector J3 does **not** include that notch.

## Power and reference

U3, MCP1700-3002E/TO, supplies 3.0 V from the 5 V input. TO-92 pin numbers are
1=GND, 2=VIN, 3=VOUT; this differs from several superficially similar regulators.
C11/C12 are 4.7 uF ceramics selected to retain at least 1 uF at working voltage.
C13/C14 bypass the supply at the sensor. C4/C9 bypass each op-amp package and
C10 supplies bulk decoupling. Do not feed this board from Uno VIN or 3.3 V.

R1/R2 and C3 form a quiet half-supply reference. U1C buffers it to VREF,
nominally 2.5 V. Filter shunt capacitors return to GND; large capacitors are
not placed directly across the reference-buffer output. Supplies share ground.
The 3 V regulator is the only source for SENSOR_3V: do not back-feed it.

## IF gain and bias

U1A and U1B are MCP6024-E/P amplifiers. This CMOS rail-to-rail part replaces
the original LM358. Each stage's approximate midband gain is
`1 + 562k/10k = 57.2`; the nominal product is 3,272 V/V before filter losses.

C1 and C6 are non-polar, low-leakage 10 uF coupling capacitors. R3/R6 provide
the amplifier input bias returns; no 400-ohm IF termination is fitted. C1
blocks the MDU2000's DC output. C2/C7, 8.2 uF, connect the 10-kilohm feedback
legs to ground; their positive terminals face R4/R7. C5/C8, 2.4 nF, parallel
the feedback resistors. The stage transfer is:

`G(s) = 1 + Rf / [(1 + s*Rf*Cf) * (Rg + 1/(s*Cg))]`

Those feedback networks produce gain shelves, not independently ideal brick-wall
high/low-pass filters. The complete cascade and coupling must be evaluated.
Measure/select C2/C7; ordinary +/-20% electrolytics will move the low edge.
The 10-second input coupling time constants justify the 60-second warmup.

## Additional analog filtering and output

U1D and U2A implement two unity-gain Sallen-Key low-pass sections. In each
section the larger feedback capacitor runs from the resistor midpoint to
the amplifier output; the shunt capacitor runs from the non-inverting input
to GND. The transfer is:

`H(s) = 1 / [1 + s*Cshunt*(R1+R2) + s^2*R1*R2*Cfeedback*Cshunt]`

The low-Q section uses 9.76k/9.76k, 120 nF feedback and 100 nF shunt
(`Q ≈ 0.548`). The high-Q section uses 4.02k/4.02k, 680 nF feedback and
100 nF shunt (`Q ≈ 1.304`). Together these approximate a four-pole Butterworth
response near 150 Hz. Their role is additional attenuation above the 80 Hz
signal band. Use stable film filter capacitors with <=2% tolerance.

U2B buffers the filter. R13/C19 isolate the ADC sampling charge and provide
an additional approximately 1.59 kHz pole. J2 pin 3, J3 pin 1 and TP6 all
connect to this same ADC_OUT signal. U2C/U2D are terminated as unloaded
followers at VREF; do not leave op-amp inputs floating.

## Calculated response

See [generated results](../hardware/analysis/README.md),
[numeric results](../hardware/analysis/nominal-response.json), and
[frequency sweep CSV](../hardware/analysis/nominal-response.csv).

At nominal component values:

| Path | Peak gain | Overall -3 dB band |
| --- | ---: | ---: |
| Analog board only | 70.01 dB | 2.86–79.6 Hz |
| Analog plus default 120 Hz digital notch | 70.01 dB | 2.86–78.2 Hz |
| Analog plus optional 100 Hz digital notch | 70.01 dB | 2.86–76.0 Hz |

The analog response at 500 Hz is approximately 67 dB below peak. That figure
is relative attenuation, not zero remaining gain; very strong out-of-band
signals must still be checked for aliasing and overload.

The linear model assumes ideal op amps, nominal passive parts, a stiff VREF
and a 400-ohm sensor source. It excludes tolerances, op-amp noise/offset,
capacitor leakage, startup, saturation, parasitics and ADC behavior.

## Digital notch and acquisition

The firmware cascades two Q=10 IIR notch sections at **120 Hz by default**.
Each section uses the standard normalized biquad coefficients generated by
`tools/analyze_design.py`, rounded to float32 for the AVR. A second coefficient
set supports 100 Hz. Change `mains_hz` in `hardware/design.json` and regenerate,
or compile with `-DDRINKWATCH_MAINS_HZ=50`. A frame flag records the actual
compiled mains setting.

The nominal two-section response exceeds 60 dB suppression at the center and
at +/-0.1 Hz error. This does not guarantee measured 60 dB rejection: an Uno's
clock tolerance shifts the notch in real frequency, and lighting/mains can
drift. D7 toggles on each ADC completion (500 Hz nominal). Measure it, set
`measured_sample_rate_hz = 2 * measured_D7_frequency` in the design manifest,
regenerate coefficients, then rebuild. This changes coefficient normalization,
not the timer's nominal 1 kHz configuration. Document the measured mains
frequency and repeat the test. Wider drift requires retuning or a separate
tracking-notch design.

The timer triggers the ADC independently of serial output. An ISR queues
samples; the main loop filters, detects and logs. An overrun counter and
sequence numbers expose dropped samples. Gaps restart settling/calibration
while preserving an existing alarm latch. The output is binary at 250000 baud,
with a CRC; the capture tool converts it to CSV. Timer1, A0 and D7 are reserved.

## Limits that measurements must resolve

With approximately 3,160 V/V gain, a 100 uV peak IF signal produces about
0.316 V peak near midband. Larger nearby motion may overload an early stage
even when the ADC signal looks acceptable. Check TP3/TP4/TP5/TP6 on a scope.
The digital notch cannot recover clipped analog signals.

The sensor's noise specification is measured in 3–80 Hz under the datasheet's
stated conditions, generally 5 V unless otherwise specified. Establish the
actual C933801 noise and current at 3 V. Similarly, the MCP6024's rail-to-rail
description does not remove load-dependent output headroom requirements.

At 10.587 GHz Doppler frequency is approximately 70.63 Hz per m/s radial
speed. A 3–80 Hz band corresponds to approximately 0.042–1.13 m/s radial
motion. Faster objects and motion across the beam can need different sensing
or bandwidth. An amplifier pass does not prove object detection coverage.

## Source documents

- [Local MDU2000 datasheet](reference/MDU2000-product-datasheet.pdf), both pages:
  C933801 identification, supply, pulse limits and broad antenna pattern.
- [Local application note](reference/microwave-solutions-application-note.pdf),
  pages 3–5: 400-ohm MDU2000 source, +1 to +2 V IF offset, typical amplifier
  target, permitted downstream notch and short-lead guidance. Its generic
  5 V oscillator advice does not override the C933801 supply requirement.
- [Microchip MCP6024](https://www.microchip.com/en-us/product/MCP6024):
  rail-to-rail quad op amp, 2.5–5.5 V supply, 10 MHz bandwidth, PDIP option.
- [MCP6021/2/3/4 family datasheet](https://ww1.microchip.com/downloads/en/DeviceDoc/20001685E.pdf):
  package pin map, bypassing, noise and output loading.
- [MCP1700 datasheet](https://docs.rs-online.com/9524/0900766b8137eacf.pdf):
  TO-92 pin map, 3.0 V option and capacitor requirements.
- [ATmega328P datasheet](https://docs.arduino.cc/resources/datasheets/ATmega328P-datasheet.pdf):
  ADC auto-trigger source, Timer1 and ADC clock requirements.
