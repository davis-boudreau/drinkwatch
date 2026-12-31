# IR concept - candidate component BOM

**IR-0.1: procurement shortlist for experiments; not a released PCB/assembly BOM.**

The one-pair column supports the first background-rejection experiment. The four-pair column is the TOTAL for a later four-pair evaluation, not an additional purchase quantity. Neither is a full-opening coverage claim.

Check existing stock before buying. Candidate parts require the selection gates below; provisional passives are evaluation allowances. Zero-quantity deferred parts are not for purchase yet. Prices and supplier stock have not been checked.

| ID | Part / material | One pair | Four pairs total | Unit | Status |
| --- | --- | ---: | ---: | --- | --- |
| IR-E01 | [TSAL6100](https://www.vishay.com/docs/81009/tsal6100.pdf) | 1 | 4 | each | candidate |
| IR-D01 | [BPV10NF](https://www.vishay.com/docs/81503/bpv10nf.pdf) | 1 | 4 | each | candidate |
| IR-U01 | [Seeed Studio XIAO RP2040 (original)](https://wiki.seeedstudio.com/XIAO-RP2040/) | 1 | 1 | board | candidate |
| IR-U02 | [OPA381AIDGKR](https://www.ti.com/product/OPA381/part-details/OPA381AIDGKR) | 1 | 4 | each | candidate |
| IR-A01 | [DGK/MSOP-8 0.65 mm pitch adapter or assembled TIA island](https://www.ti.com/product/OPA381/part-details/OPA381AIDGKR) | 1 | 4 | each | candidate |
| IR-Q01 | [2N3904BU](https://www.onsemi.com/pdf/datasheet/2n3904-d.pdf) | 1 | 4 | each | candidate |
| IR-R01 | 680 ohm, 1%, 0.25 W metal film | 1 | 4 | each | provisional |
| IR-R02 | 4.7 kohm, 1%, 0.25 W metal film | 1 | 4 | each | provisional |
| IR-R03 | 100 kohm, 1%, 0.25 W metal film | 1 | 4 | each | provisional |
| IR-R04 | 10k / 33k / 100k feedback-resistor assortment | 1 | 1 | assortment | provisional |
| IR-C01 | 10 / 22 / 47 / 100 pF compensation-capacitor assortment | 1 | 1 | assortment | provisional |
| IR-C02 | 100 nF X7R ceramic >=16 V | 5 | 10 | each | provisional |
| IR-C03 | 4.7 uF X7R ceramic >=10 V | 2 | 5 | each | provisional |
| IR-R05 | 51 kohm, 1%, 0.25 W | 1 | 1 | each | provisional |
| IR-R06 | 9.1 kohm, 1%, 0.25 W | 1 | 1 | each | provisional |
| IR-C04 | 1 uF X7R ceramic >=10 V | 1 | 1 | each | provisional |
| IR-R07 | 100 / 470 / 1000 ohm resistor assortment | 1 | 1 | assortment | provisional |
| IR-C05 | 100 pF / 1 nF / 10 nF C0G or film assortment | 1 | 1 | assortment | provisional |
| IR-A02 | Small soldered receiver/emitter prototype boards | 2 | 8 | board | candidate |
| IR-A03 | Controller carrier / small prototype board | 1 | 1 | board | candidate |
| IR-W01 | 28-30 AWG flexible stranded wire / jumper assortment | 1 | 1 | kit | candidate |
| IR-J01 | Headers and mating connectors assortment | 1 | 1 | kit | candidate |
| IR-S01 | Momentary normally-open pushbutton | 1 | 1 | each | candidate |
| IR-P01 | USB-C data cable and USB power source | 1 | 1 | set | candidate |
| IR-M01 | Rigid printable material, e.g. PETG | 1 | 1 | material allowance | candidate |
| IR-M02 | [NinjaFlex TPU 85A, user reports 3 mm filament](https://ninjatek.com/shop/ninjaflex/) | 0 | 0 | existing material | available |
| IR-M03 | Small fasteners / removable retention hardware | 0 | 0 | set | deferred |
| IR-O01 | 940 nm optical band-pass window candidate | 0 | 0 | each | deferred |
| IR-P02 | Protected single-cell Li-ion/LiPo battery | 0 | 0 | each | deferred |
| IR-P03 | Charger, power-path and regulated 3.3 V subsystem | 0 | 0 | assembly | deferred |
| IR-H01 | Haptic motor / audible alert and driver | 0 | 0 | assembly | deferred |

## Specifications and selection gates

### IR-E01 - TSAL6100

940 nm IR emitter; 5 mm leaded package; +/-10 degree half-intensity angle.

**Before selection:** Measure received contrast, beam geometry and reflection bypass at low current.

### IR-D01 - BPV10NF

PIN photodiode; 5 mm leaded package; daylight-blocking filter; +/-20 degree half-sensitivity angle.

**Before selection:** Measure ambient current, clipping and baffled acceptance; visible blocking does not reject all solar IR.

### IR-U01 - Seeed Studio XIAO RP2040 (original)

USB-C, 3.3 V GPIO/ADC, four analog inputs; nominal board outline 21 x 17.8 mm; NOT the Plus variant.

**Before selection:** Confirm exact board revision, ADC timing/noise, pin allocation and USB mechanical envelope.

### IR-U02 - OPA381AIDGKR

18 MHz transimpedance amplifier; 2.7-5.5 V supply; DGK 8-pin VSSOP/MSOP-class package.

**Before selection:** Requires suitable assembly/adapter and local feedback layout; establish compensation and ambient headroom.

### IR-A01 - DGK/MSOP-8 0.65 mm pitch adapter or assembled TIA island

Must match OPA381AIDGKR package; ordinary SOIC-8 adapter is not interchangeable.

**Before selection:** Verify land pattern and soldering method; keep photodiode and feedback loop local.

### IR-Q01 - 2N3904BU

TO-92 NPN low-side switch; actual pin orientation from manufacturer drawing.

**Before selection:** Verify package pinout, pulse settling and low-current switching.

### IR-R01 - 680 ohm, 1%, 0.25 W metal film

Conservative initial LED series resistance on 3.3 V; not final optical-power setting.

**Before selection:** Measure LED current; start around a few mA, not the emitter's peak-current rating.

### IR-R02 - 4.7 kohm, 1%, 0.25 W metal film

Initial transistor base resistor; verify with chosen drive timing.

**Before selection:** Confirm GPIO/base current and switching response.

### IR-R03 - 100 kohm, 1%, 0.25 W metal film

Initial base-emitter pull-down for off state during reset.

**Before selection:** Verify emitters remain off at boot/reset.

### IR-R04 - 10k / 33k / 100k feedback-resistor assortment

1% metal film or thin film; one feedback value populated per trial.

**Before selection:** Choose transimpedance from measured ambient plus emitter photocurrent; not maximum gain by default.

### IR-C01 - 10 / 22 / 47 / 100 pF compensation-capacitor assortment

C0G/NP0 >=16 V; provisional range, not a validated stability prescription.

**Before selection:** Select with photodiode, feedback resistance and actual PCB/wiring capacitance.

### IR-C02 - 100 nF X7R ceramic >=16 V

Procurement allowance for local analog decoupling and spares, not fitted reference count.

**Before selection:** Allocate in detailed schematic and place at IC supply pins.

### IR-C03 - 4.7 uF X7R ceramic >=10 V

Procurement allowance for local bulk filtering and spares; check bias derating.

**Before selection:** Confirm rail filtering and regulator-load compatibility.

### IR-R05 - 51 kohm, 1%, 0.25 W

Candidate upper leg for approximately 0.5 V receiver reference from 3.3 V.

**Before selection:** Check OPA381 input common-mode limits and whether shared reference needs buffering.

### IR-R06 - 9.1 kohm, 1%, 0.25 W

Candidate lower leg for approximately 0.5 V reference.

**Before selection:** Confirm reference noise, settling and load in detailed circuit.

### IR-C04 - 1 uF X7R ceramic >=10 V

Candidate reference-node filtering.

**Before selection:** Validate reference filtering; do not add arbitrary capacitance to an op-amp output.

### IR-R07 - 100 / 470 / 1000 ohm resistor assortment

Candidate ADC-output isolation values.

**Before selection:** Select for ADC acquisition settling and amplifier stability.

### IR-C05 - 100 pF / 1 nF / 10 nF C0G or film assortment

Candidate ADC charge-reservoir/filter values.

**Before selection:** Select jointly with isolation resistance and actual sampling schedule.

### IR-A02 - Small soldered receiver/emitter prototype boards

Local photodiode/TIA board and separate emitter-driver board per pair.

**Before selection:** Board outline and final circuit deferred; no long breadboard loop on TIA input.

### IR-A03 - Controller carrier / small prototype board

USB-accessible carrier for headers, reference and test points.

**Before selection:** Lay out after board/connector choices.

### IR-W01 - 28-30 AWG flexible stranded wire / jumper assortment

Power, ground, emitter control and buffered analog output; slack loops and strain relief.

**Before selection:** Wire length/gauge and routing selected after strap travel is known.

### IR-J01 - Headers and mating connectors assortment

Bench connectors only; production connector family/pinout not selected.

**Before selection:** Confirm polarity, retention, package height and required conductor count before final purchase.

### IR-S01 - Momentary normally-open pushbutton

Bench reset/acknowledge input; logic-level switch.

**Before selection:** Allocate GPIO and debounce later; onboard RGB used for preliminary status.

### IR-P01 - USB-C data cable and USB power source

USB-only bench stage; no battery connected.

**Before selection:** Confirm data-capable cable and actual analog rail noise.

### IR-M01 - Rigid printable material, e.g. PETG

Removable optical holders, baffles, fixture and pod mock-up; no food-contact claim.

**Before selection:** Printer/material compatibility and actual 940 nm opacity must be tested.

### IR-M02 - NinjaFlex TPU 85A, user reports 3 mm filament

Already owned: no new filament quantity; confirm spool label, measured diameter and printer compatibility.

**Before selection:** Printer model still open; test feed, creep, retention, repeated flexing and 940 nm opacity.

### IR-M03 - Small fasteners / removable retention hardware

Screws, inserts or clips selected with holders; no fixed size yet.

**Before selection:** Select after component envelopes and printer tolerances.

### IR-O01 - 940 nm optical band-pass window candidate

Optional improvement; wavelength band, angle behavior and dimensions not selected.

**Before selection:** Measure need and cost; dark-looking plastic is not a specified IR band-pass filter.

### IR-P02 - Protected single-cell Li-ion/LiPo battery

Capacity, size, connector and protection not selected.

**Before selection:** Measure power first, then select with enclosure; do not connect to USB/5 V pins.

### IR-P03 - Charger, power-path and regulated 3.3 V subsystem

Matched to selected cell; no portable power circuit released.

**Before selection:** Review charging/power-path behavior before any battery connection.

### IR-H01 - Haptic motor / audible alert and driver

Optional portable alert; onboard LED and host logging used first.

**Before selection:** Select with battery, noise budget and user interaction.

## Purchase guidance

Start with one emitter, one photodiode, one TIA channel and the controller. The OPA381 is a fine-pitch part: arrange a matching adapter/assembly method before ordering it. Keep its photodiode and feedback components on the same small receiver board.

The controller has four analog inputs; the four-pair evaluation uses one per receiver. More receiver channels need a separate ADC/multiplexing review. TIA inputs must not be multiplexed casually.

Use USB power initially. Battery, charger, final alert, optical filter, final connector family and final pod dimensions remain open. The original XIAO RP2040 and the Plus are different board variants.

Assortments and material allowances do not represent fitted component counts. Feedback/compensation, reference and ADC interface values will be fixed during detailed circuit design.

See [component selection](../docs/component-selection.md), [architecture](../docs/architecture.md) and [printing plan](../mechanical/printing-plan.md).
