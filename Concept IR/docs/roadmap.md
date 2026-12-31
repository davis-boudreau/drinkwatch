# Development gates

| Stage | Work | Exit evidence |
| --- | --- | --- |
| 0 - recorded | Preserve microwave work; establish IR requirements, shortlist and user printing inputs | Separate concepts, candidate BOM and recorded open decisions |
| 1 - current, one pair | Review the provisional bench schematic, then assemble one emitter, receiver and analog channel | Raw background, contrast, clipping, settling and reflection-bypass measurements |
| 2 - four pairs | Evaluate alignment and scan timing on an adjustable fixture | Measured gaps and performance across actual 69.85-101.6 mm glasses |
| 3 - component freeze | Choose final optics count/packages, controller, current limits, power and alert | Reviewed datasheets, measured power budget and agreed mechanical interfaces |
| 4 - detailed design | KiCad circuit/PCB, firmware, parametric strap/holders/pod CAD | Reviewable electronics and dimensional drawings; testable CAD and print coupons |
| 5 - integrated prototype | Print, assemble and instrument | Verified fits, retention, flex endurance, fault indication, target trials and logging |

The current work does not release a final optical circuit or printable strap.
Do not carry the microwave board's performance numbers into this concept.

The user selected one pair before four pairs. The
[one-pair KiCad draft](../hardware/one-pair/README.md) supports stage 1 with
provisional populations and test points. Its existence does not satisfy the
measurement gate or release a PCB; stage 4 remains the detailed product design.

The first coverage target can be a 5 mm opaque object, but object material,
speed range, allowable misses and false-event criteria still need agreement.
Fine powder and clear liquid remain separate research cases.
