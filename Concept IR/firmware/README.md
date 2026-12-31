# IR firmware - requirements only

No IR firmware is released yet. Select the optical front end, controller
revision and timing after the one-pair evaluation circuit is reviewed.
The preserved microwave Uno logger belongs to a different architecture.

The future implementation needs:

- Emitter-off initialization and one-emitter-at-a-time drive.
- Measured pulse/receiver settling and timestamped off-before/on/off-after data.
- Raw ADC, background estimate and emitter-contribution logging per channel.
- Known ADC reference, 3.3 V limits, gain/current settings and saturation checks.
- Weak/missing channel, alignment loss, reset, stopped scan and transport faults.
- Separate event and sensing-unavailable states; no 'drink safe' indication.
- Calibration that cannot silently learn a persistently blocked path.
- Defined full-scan time and event dwell-time margin, not just an ADC-rate claim.

Use [architecture](../docs/architecture.md) and the
[validation plan](../docs/validation-plan.md) as acceptance inputs. Logging
format, board package/version and alert logic will be chosen with the hardware.
