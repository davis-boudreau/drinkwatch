# IR status and completed checks

The active project is `Concept IR`; the previous radar project is preserved in
`Concept Microwave`. The original optical illustration and generation record
were moved into the active concept. Shared repository instructions and CI were
updated for both locations.

Completed checks:

- Preserved inventory: 275 relocated/snapshotted files, no missing files or
  unexplained changes. Path/status updates to the microwave README, microwave
  testing guide and optical concept notes are recorded separately in the
  preservation manifest.
- The active 31-line candidate procurement BOM matches its JSON source in both
  Markdown and CSV. Stage quantities, selection status, glass unit conversions
  and current local documentation links pass the concept checker.
- All six preserved microwave response/transport tests pass from the new folder.
- KiCad 10.0.9 reports zero ERC violations after relocation; its exported
  microwave netlist still matches 46 components and 111 component pins.
- Copied KiCad session-lock metadata is retained outside the archived project
  so it does not incorrectly mark the relocated project as open.

The old `hardware/drinkwatch` directory may remain empty while the original
KiCad window holds it open. Close that window and reopen the project from
`Concept Microwave/hardware/drinkwatch/drinkwatch.kicad_pro`. No active IR
design files belong in the old root hardware directory.

Open inputs: printer model/nozzle, measured filament diameter/color, actual
glass rim/contact geometry, component assembly method and final optical/power
selection. The confirmed diameter range and existing NinjaFlex are recorded
in the mechanical requirements.

A [one-pair KiCad bench draft](../hardware/one-pair/README.md) is now available
with provisional populations, local symbols, a fitted BOM and schematic PDF.
Its [verification record](../hardware/one-pair/verification.md) covers ERC and
the exported connection check. The user selected one pair first, then four.

No final IR circuit, PCB layout, optical firmware, print profile, finished
CAD/STL or physical performance is released by these checks. The next
engineering gate is the reviewed single-pair optical experiment and its
background-rejection measurements.
