# Background-rejection experiment

The user's earlier experiments were affected by ambient light, glass/liquid
reflections and nearby movement. Evaluate all three before a full strap.

## Instrumented single pair

Use the actual emitter and photodiode in adjustable opposing holders just above
the rim. Put the photodiode and TIA on the same local board. Use a reviewed,
current-limited USB-powered circuit; the procurement list is not a wiring guide.

Keep raw receiver readings. For each pulse, collect an off-before value, an on
value after measured settling, and an off-after value. Estimate background at
the on time by interpolation; equally spaced samples permit the simple average
of the two off values. Compare the received emitter contribution against its
clear-path baseline. Avoid hiding clipping behind a difference calculation.

## Test matrix

| Disturbance | Experiments | Evidence to retain |
| --- | --- | --- |
| Ambient light | Dim room, room lighting, window light, direct sun where practical, moving shadows, flickering lamps | Raw levels, noise, headroom, recovery and false events |
| Glass/liquid reflections | Empty glass, several fill levels, water, varied drink appearance, actual rims, different orientations, reflective backgrounds | Whether the emitter signal remains when the direct path is blocked |
| Nearby movement | Hand outside rim, hand over rim without dropping anything, another moving object behind receiver | False-event rate and change in synchronized reflected contribution |
| Mechanical change | Minimum/middle/maximum diameter, strap tension, tilt, glass movement and remounting | Alignment, path margin, weak/disconnected channels and repeatability |
| Contamination | Controlled droplets/condensation on removable windows | Signal loss, fault indication and recovery after cleaning |

**Reflection-bypass check:** block only the intended direct beam with an opaque
target at multiple positions. Then block the emitter completely and compare.
If the first test leaves a strong synchronized signal that changes with glass,
liquid or a nearby hand, indirect paths may defeat a simple beam-break decision.
Modulation identifies our source; it does not prove the photons took the
intended path.

## Controls worth comparing

- Receiver recessed versus exposed; several aperture depths/widths.
- A few-mA emitter drive versus lower/higher reviewed settings.
- Lower versus higher TIA gain, with compensation recalculated and measured.
- Opaque baffle materials and optical windows measured at 940 nm.
- Paired sequential pulses and, only if needed, coded/synchronous acquisition.

Dark-looking plastic can transmit IR. The BPV10NF's visible blocking is not a
narrow 940 nm band-pass filter, and sunlight contains usable near-IR background.
See the [vendor sources](sources.md). Select any extra optical filter by its
measured spectrum and angle behavior.

## Gate to proceed

Proceed to more channels only after the intended target causes repeatable,
distinguishable changes without clipping in the stated environments. Record
the environments that fail. Saturated, missing or otherwise untrustworthy
channels must report sensing unavailable rather than imply a clear opening.
