# Expandable rim sensor — optical concept V1

Concept exploration only. This is a proposed mechanical/optical arrangement,
separate from the preserved Rev B MDU2000 radar schematic and firmware in
`Concept Microwave`. No optical
PCB, receiver circuit, battery design or detection performance is implied.

![Expandable strap with embedded optical modules and watch-face electronics](expandable-rim-v1.png)

This sketch is now the starting visual for the active IR concept. The user has
since specified a 2 3/4-4 inch glass range (69.85-101.6 mm) and existing 3 mm
NinjaFlex. See the [printing plan](../printing-plan.md) and
[candidate BOM](../../hardware/bom.md). The original illustration has no fixed
dimensions; coarse adjustment and final sensor holders still need design.

## User requirements and prior experience

- A flexible, expandable strap wraps around the glass.
- The main electronics and battery occupy a watch-face-style housing.
- Emitters are embedded in the strap; receivers are distributed in it as well.
- Earlier experiments suffered from ambient light, glass/liquid reflections,
  and nearby movement. All three are explicit validation cases.

## Arrangement shown in the sketch

The strap sits around the outside of the upper glass. Embedded sensor modules
have inward-facing optical windows on a shallow raised lip, with the optical
axis above the glass rim. The opening remains uncovered. The pod sits outside
the glass and holds the controller, battery and event/status indicator.

Each representative emitter has a receiver across the opening. Only a few paths
are shown to explain the arrangement: the illustration is not a full-coverage
layout. Beam count, spacing, height, aperture size and alignment remain to be
designed for a stated glass-diameter range and minimum target size.

Rigid sensor islands are separated by expandable strap sections. Wiring needs
strain relief and deliberate allowance for extension. Ordinary flexible PCB
material must not simply be assumed to stretch with an elastic strap.

## Background-rejection hypotheses to test

1. **Restrict what each receiver sees.** Inward-facing recessed windows, short
   baffles and a matched IR optical filter may reduce unwanted illumination.
   Narrow acceptance also makes alignment more sensitive as the strap expands.
2. **Measure a known transmitted signal.** Pulse one emitter at a time and
   sample its intended receiver. Compare closely spaced emitter-off and
   emitter-on measurements, optionally using coded/synchronous detection.
3. **Preserve analog headroom.** Check the raw receiver signal for saturation
   before interpreting a difference. Subtraction cannot recover clipped data.
4. **Measure indirect paths.** Glass and liquid can redirect light from the
   active emitter. Such light is synchronized too, so modulation/subtraction
   cannot identify it as unwanted background by itself. Test whether a target
   still causes an observable change in the presence of those paths.
5. **Report loss of sensing.** Blocked, saturated, disconnected, misaligned or
   otherwise untrustworthy channels need a distinct 'sensing unavailable'
   state. A changing baseline must not silently normalize those faults away.

The decision must be based on validated changes in the received emitter
contribution, rather than absolute room brightness alone. No individual
background-rejection technique establishes immunity to all three reported issues.

## First experiment before a full strap

Build one adjustable emitter/receiver pair at the intended above-rim height,
using the actual glass and several liquid fill levels. Log raw off/on signals,
their difference, noise and saturation flags while testing ambient-light changes,
external hand movement, reflective backgrounds, condensation and objects
crossing the path. Compare a short-baffled receiver with an unbaffled one.

Then expand to a few instrumented channels on an adjustable band. Measure
coverage gaps across the opening and alignment over the diameter range. Define
the minimum object/material/speed before selecting the final channel count.
Fine powder and clear liquid require their own trials; opaque-object results
cannot be extended to them automatically.

## Deliverable and references

The illustration is an image-generated industrial-design sketch, not an
engineering drawing. Its full generation prompt is recorded in
[expandable-rim-v1-prompt.md](expandable-rim-v1-prompt.md).

Vishay describes the importance of controlled receiver sensitivity, filtering
and sunlight behavior for modulated IR light barriers:
[IR light-barrier receiver example](https://origin-www.vishay.com/en/company/press/releases/2023/2023-TSSP93038DF1PZA/).
This is background information, not a selected component or validation of this
strap. Its timing, optical field and sensitivity would require evaluation.

No alert does not establish that a drink is safe.
