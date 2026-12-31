# Concept IR - active Drinkwatch concept

**IR-0.2-draft: one-pair bench schematic and optical feasibility. PCB and
strap design follow component evaluation and receiver measurements.**

A flexible, expandable strap surrounds the upper glass. Emitters and receivers
are embedded in removable sensor holders, with their optical windows above the
rim. A watch-face-style pod contains the controller, eventual battery and alert.
The opening remains uncovered. See the [concept sketch](mechanical/concepts/expandable-rim-v1.md).

## Confirmed inputs

- Glass size range: **2 3/4 to 4 inches**, equivalent to **69.85-101.6 mm**.
  Confirm outside diameter at the actual strap contact height before CAD.
- Existing filament: **NinjaFlex, reported as 3 mm**. Manufacturer identifies
  NinjaFlex as TPU 85A. Printer model, actual feed diameter and color remain open.
- Previous tests suffered from ambient light, glass/liquid reflections and
  nearby movement. These are mandatory test cases, not solved assumptions.
- Main electronics in the watch-face pod; distributed optics in the strap.

## Start here

- **[One-pair KiCad bench prototype](hardware/one-pair/README.md)** /
  [schematic PDF](hardware/one-pair/drinkwatch-ir-one-pair.pdf): provisional
  circuit, bench interfaces and test points; four pairs follow measurement.
- **[Component BOM](hardware/bom.md)** / [CSV](hardware/bom.csv): candidate parts,
  one-pair and four-pair TOTAL quantities, existing stock and deferred items.
- [Component-selection decisions](docs/component-selection.md)
- [System architecture](docs/architecture.md)
- [Background-rejection experiment](docs/background-rejection.md)
- [Printing and strap plan](mechanical/printing-plan.md)
- [Mechanical requirements](mechanical/requirements.json)
- [Development gates](docs/roadmap.md)
- [Validation plan](docs/validation-plan.md)
- [Source documents](docs/sources.md)
- [Completed checks and open inputs](docs/project-status.md)

## Proposed first components

The shortlist is a Vishay **TSAL6100** 940 nm emitter, **BPV10NF** photodiode,
TI **OPA381** transimpedance amplifier and an original **Seeed XIAO RP2040**
controller. Parts are candidates for evaluation, not an approved production
selection. The OPA381 requires a matching fine-pitch adapter or assembled board.

Start with one optical pair, USB power and raw receiver measurements. Expand
to four pairs only after background and saturation behavior is understood.
Four pairs are an evaluation fixture, not proof of coverage across the opening.
The final optical count, circuit values and battery subsystem remain open.

## 3D-printing approach

Use the existing NinjaFlex for flexible strap trials and a rigid material for
removable optical holders/baffles. An adjustable closure should accommodate
most of the size range, leaving flexible sections to provide compliance.
The specified circular glass sizes differ by about **99.75 mm in circumference**;
the smallest circumference would need about **45.45% whole-ring extension** to
reach the largest, even before allowing for rigid sections. That is not an
approved operating strain for a printed strap or its wiring.

No final CAD, STL, component pocket or print profile is released yet. The
[printing plan](mechanical/printing-plan.md) defines the coupons and measurements
to perform after the printer and component packages are confirmed.

## Files and checks

```text
hardware/     Component manifest and generated procurement BOM
docs/         Architecture, selection, tests and sources
mechanical/   Concept sketches, user inputs and later printing/CAD requirements
firmware/     Acquisition requirements; optical firmware not implemented yet
data/         Future labeled optical measurements
tools/        BOM generator and project consistency checker
```

From the repository root:

```text
python "Concept IR/tools/generate_bom.py"
python "Concept IR/tools/validate_concept.py"
```

The microwave schematic, firmware, BOM and tests are preserved separately in
[Concept Microwave](<../Concept Microwave/README.md>). They are not IR circuitry.

This remains a sensing experiment. No alert does not establish drink safety.
