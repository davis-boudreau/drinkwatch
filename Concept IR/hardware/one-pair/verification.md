# One-pair draft verification

Checked on 27 December 2026 with KiCad CLI 10.0.9.

- Native schematic parsed successfully and exported to PDF and KiCad XML.
- ERC: **zero violations** at error/warning severity; see [erc.json](erc.json).
  Standard KiCad defaults are retained; no project-specific exclusions were added.
- Exported XML matches [design.json](design.json): **24 components, 48 connected
  pins and 3 individually isolated OPA381 NC pins**. Component values, emitter
  and detector polarity, amplifier pin mapping and the parallel feedback
  resistor/capacitor connections pass `check_one_pair_netlist.py`.
- Feedback stays local to the receiver in the schematic. The logical controller
  leads identify the original XIAO's 3V3, GND, D6/GPIO0 and A0/GPIO26 interfaces.
- Procurement BOM and repository Markdown links pass `validate_concept.py`.
- Native source regeneration produces identical schematic, project, library,
  library-table and fitted-BOM bytes. The netlist checker rejects deliberately
  reversed detector pins, a changed feedback value and an NC pin tied to ground.
- Rendered schematic reviewed for component labels, wiring and title-block
  clearance; label overlaps were corrected before the final PDF export.

ERC and connection checks establish document consistency. They do not measure
analog stability, optical sensitivity, ADC quality, circuit assembly or event
detection. No PCB layout, fabrication outputs or firmware are included.

The [bench procedure](README.md) and
[background-rejection experiment](../../docs/background-rejection.md) define
the next measurements. Record raw levels and settling before changing the trial
feedback/ADC populations or moving to four pairs.
