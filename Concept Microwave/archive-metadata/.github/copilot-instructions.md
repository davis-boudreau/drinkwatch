<!-- mermaid-ai-skills:start -->
## Mermaid Diagrams

When the user asks to create, edit, or visualize a diagram, follow the
instructions in `.github/instructions/mermaid.instructions.md`.
<!-- mermaid-ai-skills:end -->

## Electronics project

The current design is Rev B, a continuously powered 3.0 V MDU2000 C933801
front end. Read `docs/design.md`, `docs/assembly.md` and `docs/testing.md` before
changing circuit or firmware behavior. The project remains a bench prototype.

`hardware/design.json` and `tools/generate_hardware.py` generate the two-sheet
KiCad schematic, local symbol library and BOM. `tools/analyze_design.py`
generates response data and firmware notch coefficients. Keep generated files
consistent, run the documented tests and export a fresh schematic PDF after
electrical edits. Never assume the generic J1 numbering is the sensor pinout.
The default mains setting is 60 Hz with a downstream 120 Hz digital notch.
Do not claim measured performance from ERC or an ideal transfer calculation.
