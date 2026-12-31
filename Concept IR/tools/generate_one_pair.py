"""Generate the provisional one-pair KiCad schematic, local symbols and fitted BOM.

Standard library only. Does not modify the procurement BOM or microwave project.
Regeneration replaces generated files; edit design.json and this generator first.
"""
import csv
import json
import math
from pathlib import Path
import uuid

ROOT = Path(__file__).resolve().parents[1]
HW = ROOT / "hardware/one-pair"
NAME = "drinkwatch-ir-one-pair"
LIBRARY = "DrinkwatchIR"
NAMESPACE = uuid.UUID("c18a3eb0-b832-43ce-9920-d1b171e7d095")


def uid(key):
    return str(uuid.uuid5(NAMESPACE, key))


def q(value):
    return json.dumps(str(value))


def snap(value):
    return round(round(value / 1.27) * 1.27, 4)


def effects(size=1.0, extra=""):
    return f"(effects (font (size {size} {size})) {extra})"


def prop(name, value, x=0, y=0, hide=False, extra="", angle=0):
    return (f'(property {q(name)} {q(value)} (at {x} {y} {angle}) '
            + effects(extra=("(hide yes) " if hide else "") + extra) + ')')


STROKE = '(stroke (width 0.254) (type default))'


def line(*points):
    return ('(polyline (pts ' + ' '.join(f'(xy {x} {y})' for x, y in points)
            + f') {STROKE} (fill (type none)))')


def rectangle(x1, y1, x2, y2):
    return (f'(rectangle (start {x1} {y1}) (end {x2} {y2}) '
            f'{STROKE} (fill (type background)))')


# Pin coordinates are in library space (positive Y up).
# The two optical parts use logical K=1/A=2; physical lead polarity must be
# identified from the vendor package drawing. No footprint is assigned.
PINS = {
    "R": {1: ("~", "passive", -5.08, 0, 0), 2: ("~", "passive", 5.08, 0, 180)},
    "C": {1: ("~", "passive", -5.08, 0, 0), 2: ("~", "passive", 5.08, 0, 180)},
    "IR_LED": {1: ("K", "passive", -5.08, 0, 0), 2: ("A", "passive", 5.08, 0, 180)},
    "Photodiode": {1: ("K", "passive", -5.08, 0, 0), 2: ("A", "passive", 5.08, 0, 180)},
    "NPN_EBC": {1: ("E", "passive", 2.54, -5.08, 90), 2: ("B", "input", -5.08, 0, 0), 3: ("C", "passive", 2.54, 5.08, 270)},
    "OPA381_DGK": {
        1: ("NC", "no_connect", -5.08, -15.24, 90),
        2: ("-IN", "input", -12.7, 5.08, 0),
        3: ("+IN", "input", -12.7, -5.08, 0),
        4: ("V-", "power_in", 5.08, 15.24, 270),
        5: ("NC", "no_connect", 0, -15.24, 90),
        6: ("OUT", "output", 12.7, 0, 180),
        7: ("V+", "power_in", -5.08, 15.24, 270),
        8: ("NC", "no_connect", 5.08, -15.24, 90),
    },
    "Bench4": {i: (name, "passive", -10.16, 10.16 - i * 5.08, 0)
               for i, name in enumerate(["3V3", "GND", "D6_GPIO0", "D0_A0_GPIO26"], 1)},
    "TestPoint": {1: ("~", "passive", 0, -2.54, 90)},
    "PowerFlag": {1: ("pwr", "power_out", 0, 0, 90)},
}


def symbols():
    graphics = {
        "R": rectangle(-2.54, 1.016, 2.54, -1.016),
        "C": line((-0.635, -2.54), (-0.635, 2.54)) + line((0.635, -2.54), (0.635, 2.54)),
        "NPN_EBC": line((-2.54, -2.54), (-2.54, 2.54))
                   + line((-2.54, 1.27), (2.54, 2.54))
                   + line((-2.54, -1.27), (2.54, -2.54))
                   + line((0, -2.54), (2.54, -2.54), (1.27, -0.635)),
        "OPA381_DGK": rectangle(-7.62, 10.16, 7.62, -10.16),
        "Bench4": rectangle(-5.08, 7.62, 17.78, -12.7),
        "TestPoint": '(circle (center 0 1.27) (radius 1.27) ' + STROKE + ' (fill (type none)))',
        "PowerFlag": line((0, 0), (-1.27, 1.27), (0, 2.54), (1.27, 1.27), (0, 0)),
    }
    # Diode triangle points toward the cathode, which is the left-hand terminal.
    diode = line((1.27, 2.54), (-1.27, 0), (1.27, -2.54), (1.27, 2.54)) + line((-1.27, -2.54), (-1.27, 2.54))
    for kind, arrows in [
        ("IR_LED", [((0, 4), (-2, 6)), ((2, 4), (0, 6))]),
        ("Photodiode", [((-3, 6), (-1, 4)), ((-5, 6), (-3, 4))]),
    ]:
        graphics[kind] = diode
        for start, end in arrows:
            graphics[kind] += line(start, end) + line((end[0], end[1] - 1), end, (end[0] + 1, end[1]))
    result = {}
    for kind, pins in PINS.items():
        body = f'(symbol "{kind}_0_1" {graphics[kind]})'
        body += f'(symbol "{kind}_1_1" '
        for num, (name, electrical, x, y, angle) in pins.items():
            length = 5.08 if kind in ["OPA381_DGK", "Bench4"] else 2.54
            if kind == "C":
                length = 4.445
            body += (f'(pin {electrical} line (at {x} {y} {angle}) (length {length}) '
                     f'(name {q(name)} {effects()}) (number {q(num)} {effects()}))')
        body += ')'
        ref = {"R": "R", "C": "C", "IR_LED": "D", "Photodiode": "D", "NPN_EBC": "Q",
               "OPA381_DGK": "U", "Bench4": "J", "TestPoint": "TP", "PowerFlag": "#FLG"}[kind]
        names = '(pin_names (offset 0.5))' if kind in ["OPA381_DGK", "Bench4"] else '(pin_names hide)'
        result[kind] = (f'(symbol {q(kind)} {names} (in_bom yes) (on_board yes) '
                        + prop("Reference", ref) + prop("Value", kind)
                        + prop("Footprint", "", hide=True) + body + '(embedded_fonts no))')
    return result


class Sheet:
    def __init__(self, parts):
        self.parts = parts
        self.items = []
        self.used = set()
        self.pins = {}

    def text(self, text, x, y, size=1.1):
        self.items.append(f'(text {q(text)} (at {x} {y} 0) '
                          + effects(size, '(justify left bottom)') + f' (uuid {q(uid(text))}))')

    def wire(self, a, b):
        a, b = tuple(map(snap, a)), tuple(map(snap, b))
        if a != b:
            self.items.append(f'(wire (pts (xy {a[0]} {a[1]}) (xy {b[0]} {b[1]})) '
                              f'(stroke (width 0) (type default)) (uuid {q(uid(str(a)+str(b)))}))')

    def route(self, *points):
        for a, b in zip(points, points[1:]):
            self.wire(a, b)

    def dot(self, x, y):
        self.items.append(f'(junction (at {snap(x)} {snap(y)}) (diameter 0) '
                          f'(color 0 0 0 0) (uuid {q(uid("dot"+str((x,y))))}))')

    def label(self, net, point):
        x, y = map(snap, point)
        self.items.append(f'(label {q(net)} (at {x} {y} 0) '
                          + effects(1, '(justify left bottom)') + f' (uuid {q(uid(net+str((x,y))))}))')

    def stub(self, point, net, dx=0, dy=5.08):
        end = (snap(point[0] + dx), snap(point[1] + dy))
        self.wire(point, end)
        self.label(net, end)

    def comp(self, ref, x, y, angle=0):
        x, y = snap(x), snap(y)
        part = self.parts[ref]
        kind = part['symbol']
        self.used.add(kind)
        bom = 'no' if ref.startswith('#') else 'yes'
        property_angle = 0
        if kind == 'OPA381_DGK':
            rx, ry, vx, vy = x+21.59, y+17.78, x+21.59, y+21.59
            align = '(justify left)'
        elif kind in ['R', 'C', 'IR_LED', 'Photodiode'] and angle in [90, 270]:
            rx, ry, vx, vy = x+5.08, y-1.27, x+5.08, y+2.54
            align = '(justify left)'
            property_angle = 90
        else:
            offset = 17.78 if kind == 'Bench4' else 8.89
            rx, ry, vx, vy = x, y-offset, x, y-offset+3.81
            align = ''
        self.items.append(f'(symbol (lib_id "{LIBRARY}:{kind}") (at {x} {y} {angle}) (unit 1) '
                          f'(in_bom {bom}) (on_board {bom}) (dnp no) (uuid {q(uid(ref))}) '
                          + prop('Reference', ref, rx, ry, ref.startswith('#'), align, property_angle)
                          + prop('Value', part['value'], vx, vy, ref.startswith('#'), align, property_angle)
                          + prop('Footprint', '', x, y, True)
                          + f'(instances (project {q(NAME)} (path {q("/"+uid(NAME))} (reference {q(ref)}) (unit 1)))))')
        rad = math.radians(angle)
        pins = {num: (snap(x + px*math.cos(rad)-py*math.sin(rad)),
                      snap(y - px*math.sin(rad)-py*math.cos(rad)))
                for num, (_, _, px, py, _) in PINS[kind].items()}
        self.pins[ref] = pins
        for num in part.get('no_connect', []):
            px, py = pins[int(num)]
            self.items.append(f'(no_connect (at {px} {py}) (uuid {q(uid(ref+"NC"+num))}))')
        return pins

    def labeled(self, ref, x, y, angle=270):
        pins = self.comp(ref, x, y, angle)
        for num, net in self.parts[ref]['pins'].items():
            num = int(num)
            if len(pins) == 1:
                self.stub(pins[num], net)
            elif angle == 270:
                self.stub(pins[num], net, dy=-5.08 if num == 1 else 5.08)
            else:
                self.stub(pins[num], net, dx=-5.08 if num == 1 else 5.08, dy=0)
        return pins


def generate():
    design = json.loads((HW / 'design.json').read_text(encoding='utf-8'))
    parts = design['components']
    parts = {**parts, '#FLG01': {'symbol': 'PowerFlag', 'value': 'PWR_FLAG'},
             '#FLG02': {'symbol': 'PowerFlag', 'value': 'PWR_FLAG'}}
    s = Sheet(parts)
    s.text('DRINKWATCH IR | ONE-PAIR USB BENCH PROTOTYPE', 20, 19, 1.8)
    s.text('DRAFT: trial values, no assigned footprints, no PCB release. Measure stability, clipping and timing before expansion.', 20, 26)
    s.text('Controller interface (original XIAO RP2040, external USB-powered module)', 20, 37, 1.3)
    j = s.comp('J1', 62.23, 60.96)
    for num, net in parts['J1']['pins'].items():
        s.stub(j[int(num)], net, dx=-15.24, dy=0)
    s.text('J1 numbers identify bench leads, NOT XIAO pad numbers.', 100, 48)
    s.text('1 -> 3V3 output; 2 -> GND; 3 -> D6 / GPIO0 (TX enable).', 100, 55)
    s.text('4 -> D0 / A0 / GPIO26 (ADC). Leave the module 5V pin unused.', 100, 62)
    s.text('Use only the XIAO 3.3 V rail. Confirm board revision and available rail current.', 100, 69)
    for ref, net, x in [('#FLG01', '+3V3', 195.58), ('#FLG02', 'GND', 226.06)]:
        p = s.comp(ref, x, 80.01)
        s.stub(p[1], net)

    s.text('EMITTER ISLAND | initial series/base resistors from provisional procurement BOM', 20, 91, 1.3)
    r1 = s.comp('R1', 157.48, 110.49, 270)
    led = s.comp('D1', 157.48, 132.08, 90)
    q1 = s.comp('Q1', 154.94, 154.94)
    s.stub(r1[1], '+3V3', dy=-5.08)
    s.wire(r1[2], led[2])
    s.label('LED_A', r1[2])
    s.wire(led[1], q1[3])
    s.label('TX_C', led[1])
    s.stub(q1[1], 'GND')
    r2 = s.comp('R2', 101.6, 154.94)
    s.stub(r2[1], 'TX_EN', dx=-10.16, dy=0)
    s.wire(r2[2], q1[2])
    s.label('TX_BASE', (121.92, 154.94))
    r3 = s.comp('R3', 121.92, 175.26, 270)
    s.wire((121.92, 154.94), r3[1])
    s.dot(121.92, 154.94)
    s.stub(r3[2], 'GND')
    s.labeled('C1', 40.64, 123.19)
    s.text('Measure current from voltage across R1; verify off state on reset.', 20, 199)
    s.text('Q1: onsemi pin 1=E, 2=B, 3=C. D1: logical 1=K, 2=A.', 20, 206)

    s.text('RECEIVER ISLAND | photodiode, TIA, reference and feedback stay together', 208, 91, 1.3)
    u = s.comp('U1', 299.72, 149.86)
    s.stub(u[7], '+3V3', dy=-5.08)
    s.stub(u[4], 'GND', dy=-5.08)
    s.stub(u[3], 'VREF', dx=-10.16, dy=0)
    pd = s.comp('D2', 241.3, 166.37, 270)
    s.route(pd[1], (241.3, u[2][1]), u[2])
    s.stub(pd[2], 'GND')
    s.label('SUM', (254, u[2][1]))
    for ref, yy in [('C5', 109.22), ('R7', 123.19)]:
        p = s.comp(ref, 299.72, yy)
        s.wire((269.24, yy), p[1])
        s.wire(p[2], (330.2, yy))
    s.route((269.24, 109.22), (269.24, u[2][1]))
    s.dot(269.24, 123.19)
    s.dot(269.24, u[2][1])
    s.route((330.2, 109.22), (330.2, 149.86), u[6])
    s.dot(330.2, 123.19)
    s.label('TIA_OUT', (330.2, 149.86))
    adc = s.comp('R6', 354.33, 149.86)
    s.wire((330.2, 149.86), adc[1])
    s.dot(330.2, 149.86)
    s.stub(adc[2], 'ADC0', dx=10.16, dy=0)
    s.labeled('C6', 375.92, 176.53)
    s.text('D2 K at SUM, A at GND: reverse bias about 0.50 V.', 208, 193)
    s.text('Photocurrent raises output: VOUT approximately VREF + IPH * RF.', 208, 200)
    s.text('RF/CF and ADC RC are trial populations; measure ringing and settling.', 208, 207)

    s.text('LOCAL RECEIVER REFERENCE / SUPPLY', 20, 222, 1.3)
    s.labeled('R4', 40.64, 240.03)
    s.labeled('R5', 86.36, 240.03)
    s.labeled('C4', 132.08, 240.03)
    s.labeled('C2', 177.8, 240.03)
    s.labeled('C3', 223.52, 240.03)
    s.text('VREF = 3.3 * 9.1 / (51 + 9.1) = 0.500 V nominal. Allow settling after power-up.', 20, 263)
    s.text('Place C2 at U1 supply pins; keep SUM short and clean. No test pad or strap wire on SUM.', 20, 270)
    s.text('TEST POINTS', 270, 37, 1.3)
    for ref, x in [('TP1', 281.94), ('TP2', 318.77), ('TP3', 355.6), ('TP4', 281.94), ('TP5', 318.77), ('TP6', 355.6)]:
        s.labeled(ref, x, 53.34 if ref in ['TP1', 'TP2', 'TP3'] else 76.2, angle=0)

    lib = symbols()
    embedded = '\n'.join(lib[k].replace('(symbol '+q(k), '(symbol '+q(LIBRARY+':'+k), 1) for k in sorted(s.used))
    header = (f'(kicad_sch (version 20250114) (generator "eeschema") (generator_version "10.0") '
              f'(uuid {q(uid(NAME))}) (paper "A3") '
              f'(title_block (title "Drinkwatch IR - one-pair USB bench draft") (date "2026-12-27") '
              f'(rev {q(design["revision"])}) (comment 1 "Provisional schematic; measure before PCB layout")) '
              f'(lib_symbols {embedded})\n')
    (HW / (NAME+'.kicad_sch')).write_text(header+'\n'.join(s.items)+'\n(embedded_fonts no))\n', encoding='utf-8')
    (HW / (LIBRARY+'.kicad_sym')).write_text('(kicad_symbol_lib (version 20241209) (generator "kicad_symbol_editor")\n'+'\n'.join(lib.values())+'\n)\n', encoding='utf-8')
    (HW / 'sym-lib-table').write_text(f'(sym_lib_table (version 7) (lib (name "{LIBRARY}") (type "KiCad") (uri "${{KIPRJMOD}}/{LIBRARY}.kicad_sym") (options "") (descr "One-pair IR bench symbols; footprints intentionally unassigned")))\n', encoding='utf-8')
    project = {'meta': {'filename': NAME+'.kicad_pro', 'version': 1},
               'text_variables': {'REVISION': design['revision'], 'STATUS': design['status']}}
    (HW / (NAME+'.kicad_pro')).write_text(json.dumps(project, indent=2)+'\n', encoding='utf-8')
    with (HW / 'fitted-bom.csv').open('w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['Reference', 'Value', 'Quantity', 'Footprint', 'Status'])
        for ref, part in design['components'].items():
            writer.writerow([ref, part['value'], 1, '', 'Provisional bench schematic'])
    print(f'Generated one-pair draft: {len(design["components"])} components; project, schematic, local symbols and fitted BOM.')


if __name__ == '__main__':
    generate()
