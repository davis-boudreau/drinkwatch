# IR hardware - selection phase

[components.json](components.json) is the candidate procurement source.
[bom.md](bom.md) and [bom.csv](bom.csv) are generated from it. Quantities are
evaluation supplies, not fitted schematic references or a production board BOM.

One-pair and four-pair columns are total requirements at each stage. Several
rows are assortments for tuning; zero-quantity rows are existing stock or
deferred items, as stated by status. Components are not all approved for purchase.

A [one-pair KiCad bench draft](one-pair/README.md) is available, including a
native schematic, PDF, local symbols and fitted schematic BOM. The user selected
one pair first, then four pairs after measurement. Its values and lead interface
are provisional; no PCB layout or production pinout is released. Gain,
compensation and ADC timing still need bench validation; battery and physical
connector choices remain open.

```text
python "Concept IR/tools/generate_bom.py"
```

Run this from the repository root. See [component-selection.md](../docs/component-selection.md).
