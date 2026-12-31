# Drinkwatch — MDU2000 electronics experiment

> **Preserved microwave concept.** Active development has moved to
> [Concept IR](<../Concept IR/README.md>). This folder retains the Rev B radar
> project, references, tools, tests and local history. Run the commands below
> with **Concept Microwave as the working directory**, not the repository root.

**Rev B: a 3.0 V microwave Doppler sensor front end and Arduino Uno bench logger.**
The design targets approximately 70 dB gain and a 3–80 Hz signal band, with
additional analog anti-alias filtering and a **120 Hz digital lighting notch
for 60 Hz mains**. A 100 Hz setting is available for 50 Hz mains.

This is an experimental motion logger, **not a drink-safety or spiking detector**.
An unlit LED does not mean a drink is safe. Test with water and harmless objects;
do not use real drugs. Electronics performance and target coverage require
separate validation.

## Build documents

- [Schematic PDF — two sheets](hardware/drinkwatch/drinkwatch.pdf)
- [KiCad project](hardware/drinkwatch/drinkwatch.kicad_pro)
- **[Component list / BOM](hardware/bom.md)** · [CSV for ordering](hardware/bom.csv)
- [Design and requirements](docs/design.md)
- [Assembly, connector assignments and test points](docs/assembly.md)
- [Verification and bench-test procedure](docs/testing.md)
- [Firmware and capture format](docs/data-format.md)
- [Calculated frequency response](hardware/analysis/README.md)
- [Completed checks and remaining bench validation](docs/verification-record.md)
- [Revision history](CHANGELOG.md)
- [Active optical strap concept](<../Concept IR/mechanical/concepts/expandable-rim-v1.md>) — separate from this Rev B radar circuit

## What is included

The amplifier uses two **MCP6024-E/P** quad rail-to-rail op amps, two gain stages,
a buffered 2.5 V reference, four-pole low-pass filtering, an ADC driver and a
**MCP1700-3002E/TO** 3.0 V regulator. The BOM contains 46 board components:
13 resistors, 19 capacitors, three ICs, three connectors and eight test points.
The sensor, Uno, sockets and construction materials are listed separately.

Nominal calculations give **70.01 dB**, **2.86–79.6 Hz** for the analog board,
and approximately **2.86–78.2 Hz** including the default 120 Hz digital notch.
Analog attenuation at the 500 Hz Nyquist frequency is approximately **67 dB
below peak**. The notch target is >=60 dB suppression of the lighting-frequency
component, subject to clock calibration, interference stability and measurement.

**Status: schematic prototype, not bench validated.** There is no routed PCB,
Gerber set or measured performance claim. Capacitor footprints await selection
of actual physical parts. KiCad sources, local symbols, PDF, BOM, calculations
and firmware are included so the experiment can be reviewed and built.

## Before applying power

1. Use the exact sensor variant **MDU2000 C933801, 10.587 GHz, 3.0 V**.
   The regulator must deliver **2.85–3.15 V at the module under load**.
   Never connect this sensor to the Uno's 3.3 V, 5 V or VIN pin.
2. Verify physical sensor terminals. **J1 numbering is not the module pinout.**
   J1 is sensor power/IF/GND. J2 is Uno 5 V/GND/A0.
   **J3 is now an analog output/GND connector**, not a 3 V power input.
3. Test rails, bias and each amplifier stage with instruments before connecting
   A0. Use shared ground and verify output voltages remain within ADC limits.
4. Start with continuous sensor power. Pulsed operation and an IF sample-and-hold
   are not implemented in this revision.

The manufacturer's local [datasheet](docs/reference/MDU2000-product-datasheet.pdf)
and [application note](docs/reference/microwave-solutions-application-note.pdf)
are retained as references. The MDU2000's IF has approximately +1 to +2 V DC,
which the input capacitor blocks. The generic note's 5 V advice applies to
other variants; use the C933801's 3 V requirement.

## Firmware and logging

Open [the sketch](firmware/drinkwatch_prototype/drinkwatch_prototype.ino) in
Arduino IDE and select **Arduino Uno R3 / ATmega328P at 16 MHz**. The Uno R4
uses different hardware and is not supported by this acquisition code.

The firmware samples A0 using Timer1-triggered ADC conversions at nominal
1,000 samples/s, applies two lighting-notch sections, waits 60 seconds for
settling, then measures five seconds of quiet calibration. A starting alarm
rule of 20 threshold hits in a 100-sample window latches the built-in LED until
reset. Thresholds and detection performance remain unvalidated.

The stream is **binary at 250000 baud**, not text CSV in Serial Monitor.
The capture tool writes CSV plus experiment metadata:

```text
python -m pip install -r tools/requirements.txt
python tools/capture.py --port COM3 --output data/trial-001.csv --seconds 120 --label "quiet baseline, lighting on"
```

Replace COM3 with your board's port. Keep the setup still during calibration.
Raw and filtered readings are recorded. Overrun counters, sequence gaps and CRC
checks expose acquisition problems. D7 provides a nominal 500 Hz timing output
for measuring actual ADC rate and calibrating the notch. See the test guide.

The notch is **in firmware after the ADC**. The analog output and raw ADC channel
are unnotched. Lighting interference must not clip any preceding analog stage.

## Repository layout

```text
hardware/                 Component manifest, BOM, nominal analysis
  drinkwatch/            KiCad project, two schematic sheets, local symbols, PDF
firmware/
  drinkwatch_prototype/  Uno sketch and generated filter configuration
docs/                    Design, assembly, testing and capture documentation
  reference/             Manufacturer PDFs
  archive/               Historical Rev A review
tools/                   Hardware/BOM generators, analysis, netlist check, capture
tests/                   Response, float32 notch and transport verification
data/                    Labeled experimental measurements and metadata
```

## Updating and checking the design

Python generators/tests need only Python 3.10+; live capture additionally needs
pyserial. Edit `hardware/design.json` and the topology generator, then run:

```text
python tools/generate_hardware.py
python tools/analyze_design.py
python -m unittest discover -s tests -v
```

Re-export the KiCad netlist/PDF, run ERC and compare actual connections with
`tools/check_netlist.py`. Compile the Uno firmware after changing acquisition
or generated coefficients. Full commands and physical acceptance tests are
in [the testing guide](docs/testing.md). Keep generated sources and documents
together when recording a design revision.
