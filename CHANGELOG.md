# Project changes

## IR-0.2-draft - 27 December 2026

- Added the one-pair USB bench KiCad project, native schematic, local symbol
  library, PDF and separate fitted BOM. The user selected one pair before four.
- Recorded provisional emitter, receiver/reference and ADC populations, bench
  interfaces, test points and the measurement gate before replication/layout.
- Added reproducible source generation and an exported KiCad netlist checker.
- Placed the mechanical concept sketch, notes and generation prompt under
  `Concept IR/mechanical/concepts` and updated references.

## IR-0.1 - 26 December 2026

- Made `Concept IR` the active direction and preserved the radar work under
  `Concept Microwave`, including its KiCad local history and build files.
- Relocated the original optical sketch, generation record and concept notes
  into the active concept. Root repository metadata is shared; its previous
  microwave-specific versions are copied into the microwave archive metadata.
- Added a candidate procurement BOM with one-pair and four-pair total quantities,
  component-selection gates and clearly deferred battery/production items.
- Recorded the user's 2 3/4-4 inch glass range and existing 3 mm NinjaFlex.
  Added coarse-adjustment/flexible-section planning and printer/material tests.
- Added architecture, background-rejection and coverage tests, firmware
  requirements, source links and a staged path to later detailed electronics/CAD.
- Updated repository instructions and CI paths. Microwave documentation was
  updated only to identify archive status, the new working directory and the
  location of the active IR concept; its circuit/firmware design is unchanged.

The previous radar design history remains in
[Concept Microwave/CHANGELOG.md](<Concept Microwave/CHANGELOG.md>).
