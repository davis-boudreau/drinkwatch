# Rev B verification and bench test

## Checks available without hardware

Run with `Concept Microwave` as the working directory and Python 3.10+:

```text
python tools/generate_hardware.py
python tools/analyze_design.py
python -m unittest discover -s tests -v
```

The generator writes the schematic, local symbols, expected net connections
and BOM. The analyzer writes response CSV/JSON and firmware coefficients.
These source generators are part of the design: edit the manifest/topology,
then regenerate. Hand edits to generated files will be overwritten.

Using KiCad 10's `kicad-cli`:

```text
kicad-cli sch erc --exit-code-violations --format json -o build/erc.json hardware/drinkwatch/drinkwatch.kicad_sch
kicad-cli sch export netlist --format kicadxml -o build/drinkwatch.xml hardware/drinkwatch/drinkwatch.kicad_sch
python tools/check_netlist.py build/drinkwatch.xml
kicad-cli sch export pdf -o hardware/drinkwatch/drinkwatch.pdf hardware/drinkwatch/drinkwatch.kicad_sch
```

Create `build/` first if your tool version requires it. Open the PDF afterward
to inspect readability. ERC checks connections and symbol consistency; it
cannot establish gain, noise, pin orientation on a physical module or safety.
On a restricted Windows host, KiCad may report inability to write its registry
preferences despite successfully generating output; inspect the report/artifact.

Compile with Arduino CLI and the installed AVR core:

```text
arduino-cli core install arduino:avr@1.8.8
arduino-cli compile --fqbn arduino:avr:uno --warnings all --build-path build/uno firmware/drinkwatch_prototype
```

The default is 60 Hz mains / 120 Hz notch. For 50 Hz mains, change the manifest
and regenerate or add `--build-property build.extra_flags=-DDRINKWATCH_MAINS_HZ=50`.
Compile both settings when changing acquisition/filter code. The firmware is
specific to the 16 MHz ATmega328P Uno R3; it is not a sketch for the Uno R4.

Automated tests check nominal gain/bandwidth, both notch settings including
small frequency offsets, float32 time-domain rejection, randomized passive
tolerances, and serial-frame corruption/fragmentation recovery. They do not
replace physical validation or full corner analysis.

## Equipment and records

Use a current-limited supply, DMM, oscilloscope with high-impedance probes, and
a low-distortion signal source with a calibrated attenuator. Microvolt input
signals and 60 dB rejection are difficult to measure: establish generator noise,
instrument noise and amplitude accuracy first. Do not infer deep rejection from
the lack of a visible trace. Retain component measurements, wiring photographs,
supply voltages, raw and filtered captures, mains frequency and clock calibration.

## 1. Unpowered checks

Check package orientation, continuity, common ground, capacitor polarity,
resistor values, sensor terminals and absence of rail shorts. Confirm the
regulator is the 3.0 V ordering code. Leave the sensor and Uno A0 disconnected.
Review the local [assembly guide](assembly.md).

## 2. Rails and reference

Apply current-limited regulated 5 V with no competing power source. Establish
appropriate current limits for the installed circuit; the two quad amplifiers
add several milliamps before the approximately 20–25 mA sensor load. Verify TP8,
TP1 and TP2. TP1 must remain within 2.85–3.15 V under the actual sensor load.
Inspect regulator startup and ripple before connecting the sensor. Do not use
a dead short as a load test.

Check TP3/TP4/TP5/TP6 for settling and oscillation, including on a sufficiently
fast scope timebase to reveal high-frequency instability. For the zero-input
amplifier test, terminate the sensor side of C1 through approximately 400 ohms
to a quiet reference. The non-polar input capacitor permits this temporary test.

## 3. Known-signal amplifier sweep

Keep the sensor disconnected while injecting signals. Account for generator
and attenuator output impedance so the effective source is approximately
400 ohms. Establish the actual voltage at the C1 input. Never drive the signal
generator output into a powered sensor IF output.

Begin with approximately 10 uV peak at 20 Hz. Expect about 0.57 mV peak at
TP3 and 0.032 V peak at TP4/TP6. Confirm amplitude convention (peak, RMS or
peak-to-peak). Increase the signal only after confirming linear operation.

Measure 1, 3, 10, 20, 40, 50, 80, 100, 120, 150, 200, 340, 500 and 1,000 Hz.
Use smaller input levels wherever a stage could overload; account for changing
input amplitude when calculating gain. Compare with the generated response,
especially the overall -3 dB edges and rejection beyond 500 Hz.

Target 69–71 dB peak, approximately 3–80 Hz bandwidth, and at least 60 dB analog
attenuation at 500 Hz relative to the peak. The exact acceptance windows are
in [design.md](design.md). A stage that clips invalidates that sweep point.

## 4. Acquisition and notch

Upload the compiled Uno firmware. Use the [capture tool](data-format.md), not
the text Serial Monitor. Check that sample sequences are continuous, the
overrun counter stays zero and no filter-range errors occur under sustained
logging. A compile pass does not verify real-time throughput or ISR timing.

Measure D7 with a frequency counter/scope. Its frequency is half the actual
ADC sample rate. Update `measured_sample_rate_hz` in `hardware/design.json`,
regenerate coefficients with `tools/analyze_design.py` and recompile if needed.
Pass `--sample-rate` to the capture tool for accurate timestamps. Verify mains
frequency; matching nominal frequencies alone is insufficient for deep rejection.

With the sensor still disconnected, inject a stable 120 Hz signal for the
default configuration. Compare the raw ADC sinusoid with the filtered output,
after transients have settled. Compare like amplitude measurements, preferably
coherent sinusoid fitting; random noise does not need to disappear with the tone.
Verify the response at 20/80 Hz remains usable. For 50 Hz mode repeat at 100 Hz.

Target >=60 dB suppression of the coherent interfering component, within the
instrumental noise/quantization limit. Report an upper/lower bound if the
measurement cannot resolve that depth. Clock error, line drift and fluorescent
driver modulation may broaden the interference; retune and repeat as required.
The notch occurs **only in firmware**. J3 and `raw_adc` remain unnotched.

## 5. Actual module and overload

Power down before replacing the test source with the sensor. Confirm sensor
IF DC is approximately 1–2 V on the actual 3 V module. Observe startup and
large-reflector motion on each analog stage. Keep the stage outputs comfortably
inside their measured linear swing, including on/off lighting transients.

Connect Uno A0 only after verifying its allowed input range is respected.
Allow the firmware's 60-second warmup and five-second quiet calibration.
Persistent ADC-rail warnings restart calibration. During monitoring, the initial
alarm rule is 20 threshold hits in a 100-sample window; it is unvalidated.
Reset clears the alarm. A sample gap restarts settling and calibration.

ADC-rail flags cannot detect every instance of earlier-stage clipping. Examine
TP3 and TP4 directly. If lighting saturates an analog stage, downstream notch
filtering is insufficient: reduce interference or redesign with an earlier
analog notch / different gain distribution before claiming compliance.

## 6. Target trials

Use water and harmless objects. Record quiet periods, hand motion outside
the glass, glass movement, normal drinking and objects entering at varied
positions, speeds and angles. Include misses and false alarms. Use labeled
captures in `data/`; keep each wiring revision and configuration identifiable.
The broad antenna pattern is not a guaranteed beam across the opening.

Passing the electronics tests does not establish reliable detection of small
objects, substances or contamination. An unlit LED is never evidence that a
drink is safe. Do not use real drugs in testing.
