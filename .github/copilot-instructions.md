<!-- mermaid-ai-skills:start -->
## Mermaid Diagrams

When the user asks to create, edit, or visualize a diagram, follow the
instructions in `.github/instructions/mermaid.instructions.md`.
<!-- mermaid-ai-skills:end -->

## Electronics project

The active direction is `Concept IR`, currently in component selection and
optical feasibility. Read its README, component-selection register, architecture,
background-rejection plan and mechanical requirements before making changes.
The user's glass range is 2.75-4.0 inches (69.85-101.6 mm); existing material is
NinjaFlex reported as 3 mm. Printer model and actual feed diameter remain open.

The IR procurement source is `Concept IR/hardware/components.json`; run
`python "Concept IR/tools/generate_bom.py"` and
`python "Concept IR/tools/validate_concept.py"` from the repository root.
Keep one-pair and four-pair totals distinct from final product quantities.
The one-pair bench draft is `Concept IR/hardware/one-pair`; its fitted schematic
BOM is separate from procurement quantities. Regenerate native sources with
`python "Concept IR/tools/generate_one_pair.py"`. Verify a KiCad XML export with
`python "Concept IR/tools/check_one_pair_netlist.py" <export.xml>` after circuit
changes. Trial values and bench leads do not freeze production interfaces.
Do not freeze circuit values, strap CAD, component pockets, battery circuitry
or coverage claims before the selection/measurement gates in the IR roadmap.

The Rev B MDU2000 project is preserved under `Concept Microwave`. Run its tools
with that folder as the working directory. Its schematic, firmware and
3-80 Hz / 120 Hz processing are not an IR implementation. Its original
repository-level settings are retained under `archive-metadata`.

Do not claim measured performance from calculations or ERC. No alert is proof
of drink safety. Keep hardware, optical and mechanical assumptions explicit.
