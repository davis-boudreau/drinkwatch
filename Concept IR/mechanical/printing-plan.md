# 3D-printing and expandable-strap plan

## User inputs and size implications

Use the existing **NinjaFlex, reported 3 mm filament**. NinjaTek identifies
NinjaFlex as an 85A TPU. Confirm the spool label, actual measured diameter and
printer compatibility rather than treating filament diameter as nozzle diameter.
The printer model, nozzle and filament color remain open.

| Glass quantity | Minimum | Maximum |
| --- | ---: | ---: |
| Diameter, user range | 2.75 in | 4.00 in |
| Diameter, converted | 69.85 mm | 101.60 mm |
| Circular outer circumference, reference only | 219.44 mm | 319.19 mm |

The reference circumferences differ by **99.75 mm**. A fully elastic ring sized
to the smallest glass would need **45.45% whole-ring extension** to reach the
largest. Rigid holders and a pod reduce the length available to stretch, so the
flexible material could see greater local extension. Neither this calculation
nor published elongation-at-break establishes a usable printed working strain.

These circumferences are not strap CAD lengths: real contact height, glass
taper, rim lip, strap thickness, closure and rigid sections must be included.
Interpret the stated diameters as outer rim values until actual glasses are
measured at the intended contact location.

## Preferred construction to develop

- Coarse adjustment, replaceable strap lengths or a suitable closure covers
  most of the size range. The closure type is not selected yet.
- Printed NinjaFlex sections supply compliance and grip, with gentle transitions
  and strain relief. Avoid imposing the full range on a fixed ring by assumption.
- Rigid removable holders maintain emitter/receiver and aperture geometry.
  Start with PETG or another available rigid material after print/opacity tests.
- A raised upper lip places optical axes in air above the rim, including when
  mounted on tapered or thick-lipped glasses.
- The watch-face pod is detachable for access, cleaning around the glass and
  later electronics changes. Final dimensions follow selected packages/power.
- Wires have protected slack/service loops and separate anchor points. Neither
  ordinary copper wire nor ordinary flex PCB is assumed to stretch with TPU.

Symmetric expansion and repeatable location matter: stretching can alter pair
angles and beam spacing. An initial calibration must not be assumed to
hold across the complete diameter range.

## Print coupons before a complete strap

| Coupon / fixture | What to establish |
| --- | --- |
| Small solid/graded-wall NinjaFlex samples | Flexibility, print quality and 940 nm transmission |
| Aperture/baffle samples in candidate rigid material | IR opacity, internal reflections and usable acceptance angle |
| Holder/pocket fit coupon | Actual component/flange dimensions, retention and tolerance |
| Flexible section with intended transitions | Extension/force, creep, recovery and repeated cycling |
| Wire-channel/anchor sample | Retention, bend allowance and movement without conductor tension |
| Coarse-adjustment/closure sample | Fit and retention on minimum and maximum glasses without excessive force |

Measure on the actual printed material, orientation and layer settings.
Black appearance does not prove 940 nm opacity. Translucent NinjaFlex may be
usable mechanically while requiring separately opaque optical holders.
Do not print LED lenses, photodiodes or optical windows from ordinary filament.

## Manufacturer starting guidance

NinjaTek lists a 225-250 C extrusion range, room-temperature-to-50 C platform,
and relatively slow printing ranges for NinjaFlex. These are manufacturer
starting ranges, not a slicer profile for an unknown printer. Confirm the
printer's material guidance and spool condition before use. Do not select a
profile merely because it is labeled 95A TPU; this material is softer.

Sources: [NinjaFlex material](https://ninjatek.com/shop/ninjaflex/) and
[NinjaTek printing guidelines](https://ninjatek.com/support/printing-guidelines/).

## Design-release gates

Release parametric CAD/STLs after optical packages, PCB/adapter envelopes,
channel count, connector/wire travel, closure, printer/nozzle and measured glass
geometry are known. Set maximum operating extension, retention and glass
contact force from tests. Do not infer waterproofing or washability from TPU
alone; printed seams, electronics and the pod need separate design.

Keep early prototypes outside the drink and away from mouth contact. Existing
filament is a mechanical prototyping material, not certification of the
finished part for drink or mouth contact. Plan removable, cleanable contact
interfaces if the later product requires them.
