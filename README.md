# Drinkwatch - IR rim-sensor concept

**Active work: [Concept IR](<Concept IR/README.md>).** The microwave experiment
is preserved separately in [Concept Microwave](<Concept Microwave/README.md>).

The IR direction uses emitters and receivers embedded around a flexible,
expandable glass strap, with a watch-face-style electronics pod. Optical windows
sit above the rim. The initial priority is measuring ambient-light rejection,
reflection bypass, alignment and coverage before detailed electronics or CAD.

## Current design inputs

- Glass range: **2 3/4 to 4 inches (69.85-101.6 mm)**; verify outside diameter
  at the strap contact height before dimensional design.
- Existing material: **NinjaFlex, reported 3 mm filament**. It is already owned;
  no additional flexible spool is included in procurement quantities.
- The initial design plan combines coarse adjustment with flexible sections.
  The size range represents approximately 99.75 mm of circumference change.
- Detailed strap, holder, PCB, battery and enclosure design follow component
  selection and the first optical measurements.

## Working documents

- [One-pair IR KiCad prototype](<Concept IR/hardware/one-pair/README.md>) /
  [schematic PDF](<Concept IR/hardware/one-pair/drinkwatch-ir-one-pair.pdf>)
- **[IR component BOM](<Concept IR/hardware/bom.md>)** / [CSV](<Concept IR/hardware/bom.csv>)
- [IR concept sketch](<Concept IR/mechanical/concepts/expandable-rim-v1.md>)
- [Component-selection register](<Concept IR/docs/component-selection.md>)
- [Background-rejection experiment](<Concept IR/docs/background-rejection.md>)
- [3D-printing and strap plan](<Concept IR/mechanical/printing-plan.md>)
- [Development stages](<Concept IR/docs/roadmap.md>)
- [Project changes](CHANGELOG.md)

The BOM separates a **one-pair experiment** from a later **four-pair evaluation**.
Candidate parts are TSAL6100 emitters, BPV10NF photodiodes, OPA381 receiver
amplifiers and an original XIAO RP2040 controller. The four-pair quantities are
totals, not an additional order or a complete-coverage claim. Battery and final
optical/mechanical interfaces remain deferred.

## Repository layout

```text
Concept IR/          Active optical concept, candidate BOM, requirements and print plan
Concept Microwave/   Preserved radar schematic, firmware, BOM, references, tests and history
.github/             Shared repository instructions and checks for both concepts
```

From the repository root:

```text
python "Concept IR/tools/generate_bom.py"
python "Concept IR/tools/validate_concept.py"
```

The preserved microwave tools must be run with `Concept Microwave` as the working
directory. Do not use its amplifier or Uno firmware as an IR implementation.
No final IR schematic, optical firmware or printable production strap has been
released yet. The existing sketch is a form-factor exploration.

This is an experimental entry-event detector, not a substance identifier or
drink-safety guarantee. An unlit indicator does not establish that a drink is safe.
