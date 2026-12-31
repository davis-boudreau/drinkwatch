# IR architecture - candidate, not a released schematic

A [one-pair bench schematic draft](../hardware/one-pair/README.md) now records
the initial candidate topology, provisional values and bench lead assignments.
It is the first phase; four channels follow measured one-pair results. These
bench assignments do not freeze production interfaces or a PCB layout.

## Optical and mechanical arrangement

Place individually pulsed IR emitters and corresponding receivers in the
expandable strap, with optical axes above the glass rim. Each receiver has a
recessed, inward-facing aperture. Its photodiode and amplifier sit together on
a small rigid island. The watch-face pod carries the controller and status
functions. A later battery must be selected with the pod envelope and load.

The mechanical baseline is a 69.85-101.6 mm circular rim. Size adjustment and
flexible sections must preserve usable optical alignment. The original sketch
illustrates the arrangement, not the final beam count or strap construction.

## Proposed bench signal path

1. A controller GPIO switches an NPN emitter driver through a base resistor.
   Only one emitter is active at a time, with a series resistor limiting current.
2. The intended receiver's BPV10NF photodiode feeds a local OPA381 TIA.
3. A reviewed isolation/filter interface connects the buffered TIA output to
   the controller's 3.3 V ADC domain. Do not run the high-impedance photodiode
   node down the strap to a remote TIA.
4. Closely timed emitter-off / emitter-on / emitter-off samples estimate
   the active emitter contribution while exposing raw background and clipping.
5. The controller logs raw values, difference, channel timing and validity.
   Event and sensing-unavailable indications are separate states.

The original XIAO RP2040 provides four analog inputs. Four independently
instrumented receivers fit that evaluation limit. Additional channels need a
new ADC/multiplexing and timing review; four is not the final coverage count.

## Candidate electrical operating domain

Use USB power for initial trials and a regulated 3.3 V analog/logic domain.
Do not apply 5 V to the MCU's GPIO or ADC. Confirm the exact controller revision
and available regulator current before wiring external electronics.

An approximately 0.5 V receiver reference is a candidate, compatible with
keeping OPA381 inputs away from its upper common-mode limit on 3.3 V. Its
polarity, circuit, reference impedance and output headroom must be designed
from the actual package datasheet. The bench draft records candidate wiring
for review and measurement, rather than a final product circuit.

Feedback-resistor and compensation-capacitor assortments are for tuning, not
simultaneous population. Measure ambient plus emitter photocurrent first.
Higher gain can reduce useful headroom. The photodiode's visible-light-blocking
package still receives ambient near-IR, including sunlight.

## Acquisition requirements

Measure both the mean background and the change associated with the selected
emitter. A symmetric off/on/off sequence can reduce error from slowly changing
background; it does not remove arbitrary flicker, clipping or synchronized
reflections. Hardware timing, settling and the complete scan cycle must be
measured before selecting scan rate and threshold.

Store channel ID, timestamps, raw off-before/on/off-after, computed difference,
gain setting, emitter current, saturation/low-signal flags and test labels.
Capture reset/USB interruptions and dropped frames explicitly. Avoid an adaptive
baseline that silently learns a blocked, disconnected or misaligned channel.

## Interface and fault decisions to make later

- Confirm ADC behavior, analog gain, useful bandwidth and headroom.
- Assign GPIO, physical connector pinouts, reference topology and current limits.
- Define the shortest event to detect and the necessary full-scan period.
- Specify missing/weak-channel and saturation tests before threshold tuning.
- Decide whether motion sensing adds useful context. Do not automatically ignore
  optical events during glass movement; a real addition could occur then.
- Choose an alert and protected portable power system after measurements.

The microwave 3-80 Hz amplifier and 120 Hz firmware notch are not transferred
to this architecture. Optical modulation and event duration require a different
front end and acquisition design.
