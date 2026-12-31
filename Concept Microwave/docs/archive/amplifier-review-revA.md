# MDU2000 C933801 amplifier suitability review

> Historical review of **Rev A**, retained for the design record. File locations,
> component values, firmware behavior and outstanding issues below describe the
> original project. For current Rev B, see [the design](../design.md),
> [the assembly guide](../assembly.md) and [the BOM](../../hardware/bom.md).

Reviewed 26 December 2026. This is a design review and an ideal small-signal
calculation, not a measurement or a validated construction design.

## Conclusion

The existing circuit is a reasonable starting topology for a continuously
powered MDU2000, but **it does not meet the quoted 70 dB, 3–80 Hz, 60 dB notch
specification**. Its nominal peak gain is about 80 dB, its calculated overall
-3 dB band is approximately 2.4–221 Hz, and there is no notch filter. The
approximately 100 samples/s firmware also cannot faithfully record an 80 Hz
signal. Build it only as an instrumented experiment, with these limitations
understood, or revise the gain, filters and acquisition before evaluating it
against the application-note target.

The application note describes typical motion-detector characteristics, not a
mandatory optimum for every target. Bench measurements must establish the
gain and bandwidth appropriate to this experiment.

## Files checked

| File | Review result |
| --- | --- |
| `README.md` | Describes the prototype, correct separate 3.0 V sensor supply, coupling polarity, aliasing and existing ERC warnings. It does not establish compliance with the requested amplifier response. |
| `drinkwatch_prototype/drinkwatch_prototype.ino` | Approximately 100 samples/s; immediate five-second calibration; fixed deviation threshold; two-hit alarm latch. No frequency-selective processing, notch, oscillator pulse control or sample-and-hold control. |
| `hardware/drinkwatch/drinkwatch.kicad_sch` | Actual component values and connectivity checked through a KiCad-exported XML netlist. Two AC-coupled non-inverting amplifier stages; details below. |
| `hardware/drinkwatch/drinkwatch.pdf` | Text and component/net labels checked against the schematic/netlist. Same circuit values, connector cautions and draft status. |
| `hardware/drinkwatch/drinkwatch.kicad_pro` | Contains only `{}`; supplies no additional design configuration or validation. |
| `documents/MDU2000-product-datasheet.pdf` | Both pages checked. Identifies C933801 as 10.587 GHz, 3 V; gives variant supply tolerance, noise, pulse limits and antenna specifications. |
| `documents/microwave-solutions-application-note.pdf` | All seven pages checked, including the MDU2000 DC-offset exception on page 5 and wiring guidance. Generic 5 V oscillator advice must not override the C933801 datasheet. |
| `.github/copilot-instructions.md` | Diagram workflow instructions; no additional electrical requirements. |
| `.github/instructions/mermaid.instructions.md` | Diagram-tool instructions; no additional electrical requirements. |

There is no PCB layout, footprint assignment, measured frequency response,
noise recording, amplifier simulation model or hardware test result in the
project. Repository internals under `.git` are not circuit design inputs.

## Requirements specific to this sensor

1. **Supply:** C933801 requires 3.0 V ±0.15 V, meaning 2.85–3.15 V at the
   module. The Uno's nominal 3.3 V exceeds this operating range. J3 correctly
   requests an external regulated 3.0 V supply; the regulator is not included.
   Keep the LM358 on the separate 5 V rail as drawn, with common ground.
   The datasheet lists approximately 20 mA typical / 25 mA maximum CW current,
   but its general measurement conditions are 5 V unless otherwise stated;
   confirm actual current and noise at 3 V. Provide supply-current margin.
2. **IF source impedance:** approximately 400 ohms for the MDU2000. This does
   not call for a 400-ohm terminating resistor. The existing high-impedance,
   AC-coupled input avoids substantial loading. No external IF DC return is
   required by the application note; R3 supplies the op-amp input's DC return
   on the amplifier side of C1.
3. **IF DC level:** the note explicitly specifies approximately +1.0 to +2.0 V
   for the MDU2000, rather than the less-than-±150 mV level for other modules.
   Measure this on the actual 3 V unit. C1 blocks that offset. Its positive
   terminal is connected to A_PLUS, appropriate if that node is near 2.5 V
   and IF is below it. C6 is correctly specified as non-polarized because
   its two DC levels are nearly equal and their ordering is not assured.
4. **Doppler conversion:** using `fD = 2*fRF*v*cos(theta)/c`, 10.587 GHz gives
   approximately **70.63 Hz per m/s of radial velocity**. Thus 3–80 Hz
   corresponds to about 0.042–1.13 m/s radial speed. The difference from the
   note's rounded 70 Hz/(m/s) at 10.525 GHz does not require a different
   amplifier topology. Motion across the beam has a smaller radial component.
5. **Mains notch:** choose 100 Hz for actual 50 Hz mains or 120 Hz for actual
   60 Hz mains. The module's UK frequency designation does not determine the
   electricity supply at the test location.
6. **CW versus pulsed:** the current wiring supplies the oscillator
   continuously. That is suitable for a first experiment and requires no
   sample-and-hold. Pulsed operation would need additional power-switching,
   timing and analog sample-and-hold circuitry. The Uno's `analogRead()` does
   not implement the IF hold function described in the note. For later pulsed
   experiments, use this module's minimum 5 microsecond pulse / 1% duty-cycle
   specifications, handle its 1–2 V switched IF offset, and inset the hold
   gate approximately 1 microsecond from each oscillator-pulse edge.

## Actual amplifier response

Connectivity confirmed from the exported netlist:

- U1A: pin 3 = A_PLUS, pin 2 = A_MINUS, pin 1 = A_OUT.
- U1B: pin 5 = B_PLUS, pin 6 = B_MINUS, pin 7 = A0.
- U1 supply: pin 8 = 5V and pin 4 = GND.
- R1/R2 = 10 kilohms each, creating nominal 2.5 V VBIAS; C3 = 10 microfarads.
- C1/R3 and C6/R6 couple and bias the inputs: 10 microfarads / 1 megohm.
- Each feedback network uses 1 megohm in parallel with 470 pF, with a
  10-kilohm resistor and 10-microfarad capacitor in series to ground.
- J1: schematic pin 1 = SENSOR_3V, 2 = SENSOR_IF, 3 = GND. This is a
  generic connector assignment, **not verified physical module pin numbering**.
- J2: pin 1 = 5V, 2 = GND, 3 = A0. J3: pin 1 = SENSOR_3V, 2 = GND.

In the middle of the passband, each stage has nominal gain
`1 + 1M/10k = 101`. Two stages therefore give `101^2 = 10,201 V/V`,
or 80.17 dB before frequency-dependent losses. The quoted 70 dB is only
3,162 V/V; the existing nominal gain is about 3.2 times greater.

The individual component time constants must not be mistaken for the overall
two-stage -3 dB limits:

- C1/R3 and C6/R6 coupling corners: approximately 0.016 Hz each.
- R4/C2 and R7/C7 feedback transitions: approximately 1.59 Hz each.
- R5/C5 and R8/C8 feedback poles: approximately 339 Hz each.

For an ideal op amp, one stage's signal gain is:

`G(s) = 1 + Rf / [(1 + s*Rf*Cf) * (Rg + 1/(s*Cg))]`

Here Rf = 1 megohm, Rg = 10 kilohms, Cf = 470 pF and Cg = 10 microfarads.
The feedback produces a gain shelf: at DC each stage has unity noise gain;
at high frequencies its ideal signal gain also tends back towards unity.
These are not standalone filters that reject all signals beyond their corner.

Multiplying both stages and the input/interstage coupling responses, including
400-ohm IF source resistance, gives the following nominal result. VBIAS is
approximated as an AC ground for the table. An independent nodal calculation
including its actual R1/R2/C3 impedance agrees within 0.03 dB at the checked
frequencies from 1 to 221 Hz.

| Frequency | Total gain, V/V | Gain, dB | Relative to calculated peak |
| --- | ---: | ---: | ---: |
| 1 Hz | 2,886 | 69.21 | -10.88 dB |
| 3 Hz | 7,957 | 78.02 | -2.07 dB |
| 20 Hz | 10,098 | 80.09 | approximately 0 dB |
| 80 Hz | 9,655 | 79.70 | -0.39 dB |
| 100 Hz | 9,378 | 79.44 | -0.65 dB |
| 120 Hz | 9,059 | 79.14 | -0.95 dB |
| 200 Hz | 7,560 | 77.57 | -2.52 dB |
| 340 Hz | 5,079 | 74.12 | -5.97 dB |

Calculated peak: approximately 80.09 dB near 23 Hz. Overall -3 dB crossings:
approximately **2.43 Hz and 221 Hz**, relative to that peak. These calculations
assume nominal components, linear operation and ideal op amps; they exclude
tolerances, leakage, parasitics, noise, clipping and startup behavior.

At 100/120 Hz the circuit still has more than 9,000 V/V gain. C5/C8 therefore
provide essentially none of the specified 60 dB notch rejection. There is
also no notch in the firmware.

## LM358 suitability and practical limitations

An LM358 can amplify these low frequencies on 5 V; its bandwidth is not the
main limitation. However, it is not rail-to-rail. With a 2.5 V operating point,
positive output swing is limited well before 5 V and will depend on the exact
manufacturer, suffix, load and temperature. Treat approximately 3.5 V as an
illustrative upper output level, not a guaranteed limit for every LM358.
That leaves only about 1 V of positive excursion around the chosen bias.

With 10,000 V/V gain, a 100-microvolt-peak input already demands approximately
1 V peak at the final output. Strong motion or lighting interference can
therefore clip before the ADC approaches its 0/1023 endpoints. ADC baseline
subtraction cannot recover a clipped analog waveform.

Input bias/offset currents, low-frequency noise and electrolytic leakage also
deserve measurement with megohm resistances. The approximately matched DC
input/feedback resistances can cancel some input-bias-current error, but do
not eliminate mismatch, leakage or drift. A measured low-noise, low-bias-current
5 V rail-to-rail amplifier could improve headroom and offset performance;
verify an exact replacement's pinout, stability and low-frequency noise before
substitution. An op-amp replacement alone does not fix the filter response.

The sensor datasheet specifies noise below 30 microvolts in 3–80 Hz without
clearly identifying the amplitude convention. A 30-microvolt input component
would produce approximately 0.3 V at 80 dB gain. This is a scaling example,
not a predicted noise floor; actual noise must be measured at 3 V and in the
actual circuit's wider bandwidth.

Source for LM358 characteristics: [TI LM358 family datasheet, especially the
LM358/LM358A table](https://www.ti.com/lit/ds/symlink/lm358.pdf). The B/BA
variants have different specifications from the unsuffixed LM358.

## Firmware limitations for the proposed test

- `SAMPLE_INTERVAL_MS = 10` gives at most about 100 samples/s and a Nyquist
  limit around 50 Hz. An 80 Hz tone can appear near 20 Hz. A 120 Hz lighting
  signal can also appear near 20 Hz; 100 Hz can alias near DC. Actual jitter
  and mains drift make these approximate examples.
- To record a 3–80 Hz signal, sampling must exceed 160 samples/s, with margin
  and an analog anti-alias filter. A practical starting acquisition rate is
  500–1,000 samples/s with suitable analog filtering. Choose the filter order
  and sample rate together based on measured out-of-band interference.
  Digital filtering cannot undo aliasing or analog clipping.
- If keeping the original approximately 221 Hz analog band for exploratory
  tests, plan acquisition and anti-alias attenuation for that wider band.
  A bare 500 samples/s acquisition rate offers very little transition band.
- Full five-column CSV at 500–1,000 samples/s can exceed a 115200-baud link.
  Use a compact acquisition format, an appropriately verified higher baud
  rate, or buffered logging, and verify sample timing. Keep sampling independent
  of serial transmission using an appropriate timer/acquisition design.
- Raising the rate changes the meaning of 500 calibration samples and the
  10-sample hit window. Preserve intended time durations explicitly when
  revising acquisition.
- Calibration begins immediately after reset. R3*C1 and R6*C6 are each about
  10 seconds. Coupled charging and amplifier saturation can make startup
  complicated; a five-second calibration is not evidence of settling. Watch
  the stage outputs until stable, then reset the separately powered Uno to
  calibrate while leaving the sensor and amplifier powered.
- The algorithm tests individual deviations, not spectral content or motion
  identity. Its minimum threshold of 20 ADC counts is approximately 98 mV
  at a nominal 5 V reference, or about 10 microvolts input-referred at 80 dB.
  The six-sigma noise rule may set a much higher threshold. These values do
  not establish a minimum detectable object size or reliable detection rate.

## Suggested revision to approach the quoted response

For the same two-stage topology, the following **unbuilt, calculated starting
values** approach the gain and bandwidth target:

| Components | Existing | Candidate |
| --- | --- | --- |
| R5, R8 | 1 megohm | 562 kilohms, 1% |
| R4, R7 | 10 kilohms | Retain |
| C5, C8 | 470 pF | 2.4 nF, stable dielectric |
| C2, C7 | 10 microfarads | 8.2 microfarads, measured capacitance preferred |

Keeping C1/C6/R3/R6 unchanged, the same ideal calculation gives about
**70.01 dB peak and 2.86–80.1 Hz overall -3 dB bandwidth**. A measured
7.8-microfarad value for C2/C7 gives approximately 3.00–80.3 Hz and 70.00 dB.
Electrolytic tolerances can move these edges appreciably. Reducing Rf also
changes the DC bias-current compensation; recheck offsets. These candidate
values have not been applied to the schematic or PDF.

This revision still needs:

1. A designed and measured 100/120 Hz notch if the stated lighting rejection
   is required. A 60 dB notch means a factor of 1,000 in amplitude relative
   to its passband response. Ordinary loose-tolerance RC parts cannot simply
   be assumed to achieve that depth. An analog notch needs matching/tuning;
   a digital notch needs adequate sampling, frequency accuracy and enough
   preceding analog headroom to avoid clipping. Verify depth with instruments
   whose noise and distortion permit that measurement.
2. Adequate analog anti-alias rejection for the chosen acquisition rate.
3. Measured output headroom, noise, gain and settling.

Avoid placing two identical filter corners at exactly 3 and 80 Hz and assuming
the cascade retains those -3 dB edges: the losses of both stages combine.

## Bench-test sequence

1. **Check construction unpowered.** Confirm the actual sensor terminal
   identities against its orientation drawing and unit marking; do not wire
   by J1 numbering. Check LM358 pin 8/pin 4 and capacitor polarity. Keep IF
   wiring short; the application note recommends at most approximately
   1.5 cm, with screened leads preferred. Place C4 close to the LM358 supply
   pins. Add local sensor supply bypassing appropriate to the 3 V regulator;
   the schematic presently shows no sensor-rail bypass capacitor. Follow the
   regulator's stability/capacitance requirements and keep digital return
   currents away from the IF input.
2. **Test the amplifier separately first.** Leave the sensor and Uno A0
   disconnected. Use a current-limited 5 V supply. Terminate the sensor side
   of C1 through approximately 400 ohms to a quiet reference for a zero-signal
   test. Confirm approximately 2.5 V VBIAS, then watch A_OUT and A0 for
   settling, noise and oscillation. Measure actual DC offsets and both
   clipping levels; do not insist on exactly 2.500 V.
3. **Inject a known small signal.** With the sensor still disconnected, use
   a calibrated attenuator and account for the generator's source resistance
   to approximate a 400-ohm IF source. Establish the signal at the C1 input;
   avoid connecting generator outputs together with the sensor. At 20 Hz,
   10 microvolts peak should produce about 1 mV peak at A_OUT and 0.10 V peak
   at A0 in the original circuit. A revised 70 dB circuit should give about
   0.032 V peak at A0. Confirm amplitude conventions and scope bandwidth.
4. **Sweep before using the logger.** Measure amplitude/phase at 1, 3, 10,
   20, 50, 80, 100, 120, 200 and 340 Hz, and beyond the intended sampling
   Nyquist frequency. Use sufficiently small input signals to avoid clipping.
   Compare gain ratios with the calculations, then increase amplitude to map
   headroom and overload recovery. Establish a quantitative notch-depth
   measurement separately if a notch is installed.
5. **Power and check the actual sensor.** Confirm 2.85–3.15 V at its supply
   terminals under load before connection. Check IF DC with a high-impedance
   meter/scope, then connect it to C1 with shared ground. Watch both amplifier
   outputs through startup and with a large moving reflector. The measured
   IF level must justify C1 polarity.
6. **Connect A0 after voltage checks.** Verify its signal remains within the
   Uno's allowed input range, including startup and motion. Check clipping
   on the oscilloscope as well as ADC codes. Let the powered analog circuit
   settle, then reset the Uno for calibration. Use the oscilloscope for the
   frequency-response test until acquisition is revised.
7. **Test interference and actual targets.** Record quiet baseline, lighting
   on/off, hand motion outside the glass, glass movement and harmless objects
   entering the opening, at several trajectories and speeds. Compare raw
   traces, noise and clipping as well as alarms. Record misses. The module's
   datasheet gives broad 50-degree/60-degree antenna beamwidths, rather than
   a confined beam across the opening. Small, fast targets and transverse
   motion may need a different bandwidth or sensing arrangement.

Acceptance against the quoted electronics target requires measured gain near
70 dB, overall -3 dB edges near 3/80 Hz, the required notch depth at the local
twice-mains frequency, adequate anti-alias attenuation, and unclipped signals
over the intended test conditions. Separately establish target detection and
false-alarm performance. Passing the amplifier test does not establish that
this single-sensor arrangement can reliably detect drink contamination.

## Verification performed

KiCad 10.0.9 successfully exported the netlist. Its electrical rules check
reported **zero errors and three warnings**, all embedded LM358 symbol/library
mismatches, matching the README. Update/review that symbol in KiCad and confirm
physical package pin numbering before assembly. ERC does not evaluate analog
gain, bandwidth, noise, sensor pinout or suitability.

No firmware, schematic or existing PDF was modified. No physical test was
performed. Sources for module requirements are the project's local datasheet
(pages 1–2) and application note (especially pages 3–5); the generic note's
5 V supply and broad antenna examples must yield to the actual variant's
datasheet.
