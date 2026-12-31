# One-pair USB bench prototype

Status: **IR-0.2-draft**. The user selected one pair first, followed by four
pairs after measurement. This is a reviewable bench schematic with provisional
populations. Parts remain evaluation candidates; no order or board fabrication
is implied.

Open [drinkwatch-ir-one-pair.kicad_pro](drinkwatch-ir-one-pair.kicad_pro) in
KiCad 10, then its schematic. A
[PDF copy](drinkwatch-ir-one-pair.pdf) is available for review.
Project-local symbols are embedded and also provided in
[DrinkwatchIR.kicad_sym](DrinkwatchIR.kicad_sym).

## Files and scope

- [design.json](design.json): component values, intended connections and NC pins.
- [Native schematic](drinkwatch-ir-one-pair.kicad_sch): one emitter driver,
  photodiode/TIA, reference, ADC interface, controller leads and test points.
- [fitted-bom.csv](fitted-bom.csv): 24 schematic references, one of each;
  separate from the [procurement BOM](../bom.md), which includes assortments,
  supplies and spares. TRIAL values identify one population from an assortment.
- [erc.json](erc.json): KiCad electrical-rule report; also see
  [verification.md](verification.md) for checks and limitations.

Footprints, production connector family and PCB layout remain unassigned.
There is no `.kicad_pcb` or Gerber release. The photodiode, amplifier, reference,
feedback and bypass capacitors belong on the same compact receiver island;
only its supply, ground and buffered output travel back to the controller.
Keep the emitter and its driver on a separate island across the glass.

## Bench interface

J1 is a logical four-lead interface to an **external original XIAO RP2040**.
Its numbers are bench lead identifiers, not XIAO physical pad numbers.
The module's onboard USB connection powers the experiment.

| J1 lead | Net | XIAO marking / function |
| --- | --- | --- |
| 1 | +3V3 | 3V3 regulated output |
| 2 | GND | GND |
| 3 | TX_EN | D6 / GPIO0 output; high enables the emitter |
| 4 | ADC0 | D0 / A0 / GPIO26 analog input |

The XIAO 5V pin is unused. Confirm the actual board revision, connector wiring
and regulator current allowance before powering the external circuit. GPIO and
ADC operate at 3.3 V. Battery and alert-driver circuits are deferred.

## Candidate circuit and trial populations

R1=680 ohms limits the emitter current; R2=4.7k drives Q1 and R3=100k pulls
its base low during reset. Measure the voltage across R1 to calculate current.
The onsemi Q1 symbol uses 1=emitter, 2=base, 3=collector.
D1 and D2 use logical pin 1=cathode and 2=anode. Match actual optical leads
to the vendor package drawings before assembly; no PCB pad mapping is frozen.

U1 is OPA381AIDGKR (DGK), with 2=-IN, 3=+IN, 4=V-, 6=OUT and 7=V+;
pins 1, 5 and 8 are individually unconnected. It needs an appropriate adapter
or soldered receiver board; an ordinary SOIC-8 adapter does not fit DGK.
The [TI datasheet](https://www.ti.com/lit/ds/symlink/opa381.pdf) is the pin and
operating-limit reference. See the [source register](../../docs/sources.md)
for the optical, transistor and controller vendor documents.

R4=51k and R5=9.1k produce a nominal 0.500 V reference from 3.3 V, filtered by
C4=1uF. Its ideal RC time constant is about 7.72 ms; allow at least 50 ms after
power-up as a first trial, then verify actual settling. This reference is local
to the one receiver; sharing it across four receivers requires another review.

D2's cathode connects to SUM and its anode to ground, giving approximately
0.50 V reverse bias. Photocurrent flows out of SUM toward ground, so the
feedback causes output voltage to increase. The ideal relationship is
`VOUT = VREF + IPH * RF`; clipping and finite amplifier bandwidth limit it.

R7=10k and C5=100pF are a conservative **trial population**, selected from the
existing assortments, rather than a measured stability result. Their ideal
feedback pole is about 159 kHz; this is not a claimed system bandwidth or
approved sampling rate. Measure ambient current, output headroom, ringing and
settling before trying 33k/100k or reducing capacitance. Retain raw output and
clipping information. Do not probe SUM with a long wire or add a test pad there.

R6=1k and C6=1nF are trial ADC isolation/reservoir parts. They do not establish
an anti-alias specification. Verify the XIAO ADC acquisition behavior, output
cable capacitance and amplifier recovery with the actual off/on/off timing.
Keep R6 at the receiver output and C6 close to the controller ADC input.
C2=100nF belongs directly at U1's supply; C3=4.7uF is local bulk bypassing.

## First checks and four-pair gate

1. Review assembly and lead polarity. Check rail continuity before USB power.
2. With TX_EN held low, measure TP5 (+3V3), TP1 (VREF), TP2 (TIA_OUT), TP3
   (ADC0) relative to TP4 (GND). Check headroom in darkness and ambient light.
3. Pulse TX_EN at a slow bench rate; measure LED current through R1 and verify
   emitter-off behavior during boot/reset. TP6 exposes the collector node.
4. Scope the buffered output for oscillation, clipping and recovery. Measure
   settling before setting sample delays; no optical firmware is supplied yet.
5. Run the [background-rejection experiment](../../docs/background-rejection.md)
   and retain labeled raw off/on/off readings for actual glasses and liquids.

After the one-pair gate, replicate the measured receiver and emitter islands.
A possible future allocation keeps A0-A3 for receivers and D6-D9 for emitter
enables. Only D6 and A0 are assigned in this draft. Confirm the complete GPIO,
current, reference, wiring and scan-time budgets before creating that revision.
Four pairs remain an evaluation fixture; coverage must be measured.

An unlit indicator does not establish drink safety.

## Regenerate and check

Run from the repository root (KiCad CLI must be on PATH for export commands):

```text
python "Concept IR/tools/generate_one_pair.py"
kicad-cli sch export netlist --format kicadxml --output "build/ir-one-pair/one-pair.net.xml" "Concept IR/hardware/one-pair/drinkwatch-ir-one-pair.kicad_sch"
python "Concept IR/tools/check_one_pair_netlist.py" "build/ir-one-pair/one-pair.net.xml"
kicad-cli sch erc --format json --exit-code-violations --output "Concept IR/hardware/one-pair/erc.json" "Concept IR/hardware/one-pair/drinkwatch-ir-one-pair.kicad_sch"
kicad-cli sch export pdf --output "Concept IR/hardware/one-pair/drinkwatch-ir-one-pair.pdf" "Concept IR/hardware/one-pair/drinkwatch-ir-one-pair.kicad_sch"
python "Concept IR/tools/validate_concept.py"
```

Create `build/ir-one-pair` before exporting. Edit `design.json` for values/nets
and `generate_one_pair.py` for symbols/placement. Regeneration replaces the
schematic, project, local library and fitted BOM; preserve manual KiCad edits
in those sources before regenerating.
