# Design revisions

## Rev B — 2026-12-26

- Replaced the two-stage LM358 draft with two MCP6024-E/P quad amplifiers,
  approximately 70 dB gain, a buffered reference, and additional four-pole
  anti-alias filtering. Added an ADC output driver, local supply bypassing,
  terminated spare amplifiers and labeled test points.
- Added a fixed 3.0 V MCP1700 sensor regulator for the C933801. J3 is now an
  analog output connector; it is no longer an external 3 V power input.
- Added timer-triggered 1 ksample/s acquisition, two cascaded lighting notches,
  60-second warmup, five-second calibration, queue-overrun reporting and binary
  CRC-protected capture. Default mains setting is 60 Hz / 120 Hz notch.
- Organized hardware, firmware, documentation, references, measurements,
  generators and verification. Added grouped BOM in Markdown/CSV and nominal
  response results. Kept the initial review as a historical Rev A document.
- No PCB layout or physical validation is included in this revision.

## Rev A — initial experiment

Two AC-coupled LM358 stages with approximately 80 dB gain, approximately
2.4–221 Hz bandwidth, no lighting notch and approximately 100 samples/s logging.
See [the archived design review](docs/archive/amplifier-review-revA.md).
