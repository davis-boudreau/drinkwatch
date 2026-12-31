# Acquisition and data capture

Upload `firmware/drinkwatch_prototype/drinkwatch_prototype.ino` to a 16 MHz
ATmega328P Uno R3. The stream is **binary at 250000 baud, 8N1**, 1,000 samples/s.
The old 115200-baud CSV protocol is no longer used. Opening the serial port
usually resets an Uno; the initial 60-second settling interval is intentional.

Install the live-capture dependency and record a new trial:

```text
python -m pip install -r tools/requirements.txt
python tools/capture.py --port COM3 --output data/quiet-001.csv --seconds 120 --label "water, no movement, 60 Hz mains, lighting on"
```

Replace COM3 with the actual port. Linux/macOS use their serial-device path.
Choose a new output name for every trial; existing captures are not overwritten.
Ctrl+C finishes an unlimited capture. The tool writes a CSV and JSON metadata
sidecar recording conditions and transport diagnostics. It can also decode a
previously saved binary stream with `--input path.bin` instead of `--port`.
Use `--sample-rate ACTUAL_RATE` after measuring D7 to correct timestamps.

## Packet definition

Each packet is 16 bytes. Multibyte fields are little endian.

| Byte offset | Size | Meaning |
| ---: | ---: | --- |
| 0 | 2 | Synchronization bytes AA 55 |
| 2 | 1 | Protocol version, currently 1 |
| 3 | 1 | Flags below |
| 4 | 4 | uint32 ADC sequence; increments even when the ring buffer drops a sample |
| 8 | 2 | uint16 raw ADC value, 0–1023 |
| 10 | 2 | int16 filtered signal times 16; divide by 16 for ADC counts |
| 12 | 2 | uint16 cumulative queue-overrun counter, saturating at 65535 |
| 14 | 2 | CRC-16/CCITT-FALSE over bytes 2–13, initial FFFF, polynomial 1021 |

| Flag mask | Meaning |
| ---: | --- |
| 0x01 | Warmup |
| 0x02 | Calibration |
| 0x04 | Alarm latched |
| 0x08 | Raw ADC <=20 or >=1003; rail-proximity warning |
| 0x10 | At least one queue overrun since reset |
| 0x20 | Filter output nonfinite or outside packet's signed fixed-point range |
| 0x40 | Compiled for 50 Hz mains / 100 Hz notch; clear means 60 Hz / 120 Hz |
| 0x80 | Reserved, must be zero |

`filtered_counts` is the notched signal after subtracting nominal midscale 512.
It is not centered on the learned baseline in the packet. The detector learns
its own mean/noise after settling. The packet's 1/16-count precision retains
filter fractions; it does not increase the ADC's physical resolution.

Sequence wraps after approximately 49.7 days at 1 ksample/s. The decoder handles
wraparound and assigns a new `epoch` on a detected board reset. Packet timestamps
come from the sequence and declared sample rate, not USB arrival time. Treat
any sequence gaps, overruns, rail warnings or filter-range flags as compromised
measurements; investigate before using those trials to claim performance.

The UART carries 16 kB/s, 64% of its nominal 250000-baud capacity. No human text
is mixed into the stream. Check loss/CRC diagnostics on the actual host, cable
and board. The AVR timer does not share a clock with the mains: calibrate.
