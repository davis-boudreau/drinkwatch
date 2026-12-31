# IR validation plan

## Repository checks

```text
python "Concept IR/tools/generate_bom.py"
python "Concept IR/tools/validate_concept.py"
```

Checks cover staged BOM quantities/status, generated-file consistency, the
glass-size unit conversions, local documentation links and concept separation.
They do not verify electrical performance or printability.

## Before detailed design

Measure actual glass outside diameters at the proposed contact height, rim lip,
taper and wall thickness. Confirm printer model, extruder/feed compatibility,
actual NinjaFlex diameter, nozzle and available rigid material. Check whether
the existing spool color blocks or transmits the sensing wavelength.

Choose the one-pair components and assembly method, then design its current
limits, TIA, compensation, reference and ADC interface. Scope the receiver's
headroom, stability, pulse settling and recovery before attaching the ADC.
Verify GPIO/ADC voltage limits, LED-off-at-reset and one-emitter-at-a-time logic.

Run the [background matrix](background-rejection.md) and save labeled raw
measurements, including unsuccessful cases. A controller's nominal ADC speed
does not establish the complete optical scan rate.

## Coverage and timing

On the four-pair fixture, map the whole opening at minimum, intermediate and
maximum diameters, including near the rim and between beams. Four channels are
not presumed sufficient. Establish beam size, pair mapping, optical overlap,
sampling blind intervals, object dwell time and false events.

For each target and trajectory, record release conditions, speed estimate,
raw waveform, validity and event result. Compare with similar hand motion that
does not release anything. Keep calibration and independent test trials separate.

## Mechanical and printed parts

After component selection, print holder-fit, aperture-opacity, wire-retention,
flexure and closure coupons before a complete strap. Check the user's actual
NinjaFlex for creep, hysteresis, repeated flexing and remounting on glass. Log
force/extension and retention; do not infer a usable strain limit from elongation
at break. Verify no sharp feature or excessive clamping force threatens the glass.

## Fault behavior and portable stage

Test receiver saturation, disconnected receiver, stuck emitter, blocked window,
weak/misaligned pair, stopped scan, reset and host disconnection. Specify event
and sensing-unavailable indications separately. Adaptive baselines must not
silently absorb persistent faults.

After measured power and enclosure review, select the protected battery,
charger/power-path and alert. Verify their behavior separately before portable
integration. No charging or battery connection is released at this stage.

No alert does not establish drink safety. Target-entry detection and any
substance-identification claim are separate problems.
