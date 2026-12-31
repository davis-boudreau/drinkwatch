# Component-selection register

Status: shortlist for evaluation. No order has been placed, no live stock/price
check has been made and no final PCB footprints have been frozen.

## Recommended evaluation candidates

| Function | Candidate | Reason to evaluate | Selection gate |
| --- | --- | --- | --- |
| Emitter | Vishay TSAL6100 | 940 nm, leaded optical package with narrower angular output than a broad flood LED | Contrast, alignment, safe low-current setting and reflected bypass |
| Detector | Vishay BPV10NF | Fast PIN photodiode with visible-light-blocking package | Ambient current and headroom on the actual glass; native acceptance still needs baffling |
| Receiver amplifier | TI OPA381AIDGKR | Purpose-built low-current TIA candidate | Fine-pitch assembly method, stable compensation, output/ADC settling and overload recovery |
| Controller | Original Seeed XIAO RP2040 | Compact USB board, four analog inputs and adequate scope for timed experiments | Exact board revision, ADC quality, native USB logging and complete pin budget |
| Emitter switch | onsemi 2N3904BU | Common low-current, leaded transistor for a first test | Manufacturer pinout, measured LED current and pulse settling |
| Flexible strap | User-owned NinjaFlex, reported 3 mm | Already available; manufacturer identifies NinjaFlex as 85A TPU | Printer feed compatibility, actual diameter, creep and optical opacity |
| Rigid holders | PETG or another printable rigid material | Maintains lens/baffle geometry separately from flexible strap | Print tolerance, 940 nm opacity and retention in soft material |

Sources are in [sources.md](sources.md) and linked from the generated
[BOM](../hardware/bom.md). Package dimensions are nominal envelopes only.

## Purchasing sequence

1. Check existing controller, components, tools and filament stock.
2. Arrange an OPA381-compatible adapter or assembly service before buying that
   fine-pitch part. Do not confuse DGK/MSOP-class and SOIC footprints.
3. Obtain enough parts for one pair, including feedback/compensation options.
4. Measure background current, signal difference, settling and reflection bypass.
5. If usable, obtain the remaining pairs for a four-pair geometry experiment.
6. Select final channel count, packages, connectors and power system from the
   measured coverage and current budget, then release detailed electronics/CAD.

## Explicitly open

Feedback gain/compensation, reference circuit, ADC filtering, final beam count,
receiver apertures, final optical windows, battery size/capacity/connector,
charger/power-path, haptic or audible alert, production connector family,
component-holder pockets and pod dimensions remain open.

The default USB experiment uses the original XIAO RP2040. Its Plus variant is
a different board and its power/charging behavior must not be assumed to apply.
No battery wiring is approved by this concept BOM.

The full glass-size range needs a coarse mechanical adjustment as well as
flexibility. A printed soft strap and its wiring cannot be accepted solely from
a filament manufacturer's tensile elongation figure.
