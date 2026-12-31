# Rev B design verification record

Date: 26 December 2026. Configuration: nominal passive values, default 60 Hz
mains / 120 Hz notch, 1,000 samples/s nominal. No hardware was connected or
physically tested during this update.

| Check | Result |
| --- | --- |
| KiCad 10.0.9 electrical rules check | Zero errors, zero warnings on both sheets |
| Exported XML netlist versus expected nets and BOM | 46 components and 111 component pins matched; power flags excluded from component comparison |
| Schematic PDF | Regenerated as two pages; inspected for wiring and label readability |
| Python automated verification | Six tests passed: nominal response, both mains settings, float32 notch time response, passive tolerance samples, corrupt/fragmented frame recovery and sequence wrap/reset |
| Arduino Uno R3 compile, 60 Hz mains | Pass; 5,086 bytes flash, 718 bytes static RAM |
| Arduino Uno R3 compile, 50 Hz mains | Pass; 5,090 bytes flash, 718 bytes static RAM |

Compile environment: Arduino CLI 1.6.1, Arduino AVR core 1.8.8, AVR GCC
7.3.0-atmel3.6.1-arduino7, ATmega328P at 16 MHz. The core emitted unused-parameter
warnings in its own `new.cpp`; no project-source warnings were emitted.

Nominal analog result: approximately 70.01 dB, 2.86–79.6 Hz overall -3 dB
band, and 67.3 dB attenuation at 500 Hz relative to peak. The default digital
notch changes the combined upper -3 dB edge to approximately 78.2 Hz.
These are calculated results, not measured performance.

Pending physical checks include supply voltage/ripple under load, sensor IF DC,
startup, stability, noise, all stage clipping levels, actual sample-clock rate,
sustained logging without overruns, anti-alias rejection, measured notch depth,
lighting interference, target coverage and false alarms. Follow [testing.md](testing.md).

The GitHub Actions workflow was added for regeneration checks, numerical tests
and firmware builds. It has not been run on GitHub in this workspace. KiCad
ERC/netlist/PDF checks remain documented local checks requiring KiCad 10.
