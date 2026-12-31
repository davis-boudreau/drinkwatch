"""Generate Rev B KiCad sources and BOM from the reviewed topology and design.json.

Standard-library only. Local symbols make the project independent of installed
symbol-library versions. Pin numbers are explicitly defined and tested.
"""
import csv
import json
import math
from pathlib import Path
import uuid

ROOT = Path(__file__).resolve().parents[1]
HW = ROOT / "hardware" / "drinkwatch"
DESIGN = json.loads((ROOT / "hardware/design.json").read_text())
PARTS = {r: p for p in DESIGN["components"] for r in p["refs"]}
EXPECTED = {}
NAMESPACE = uuid.UUID("3111409d-b313-4398-82eb-b37424045e16")


def uid(key):
    return str(uuid.uuid5(NAMESPACE, key))


def snap(value):
    return round(round(value / 1.27) * 1.27, 4)


def q(value):
    return json.dumps(str(value), ensure_ascii=False)


def effects(size=1.0, extra=""):
    return f"(effects (font (size {size} {size})) {extra})"


def prop(name, value, x=0, y=0, hide=False, angle=0, justify=""):
    return f'(property {q(name)} {q(value)} (at {x} {y} {angle}) {effects(1.0, ("(hide yes)" if hide else "")+justify)})'


def pin(number, name, kind, x, y, angle, length=2.54):
    return (f'(pin {kind} line (at {x} {y} {angle}) (length {length}) '
            f'(name {q(name)} {effects()}) (number {q(number)} {effects()}))')


def symbol(name, graphics, footprint="", description=""):
    names = '(pin_names (offset 0) (hide yes)) (pin_numbers (hide yes))' if name in ['R','C','CP','TP','PWR_FLAG'] else '(pin_names (offset 0.5))'
    return (f'(symbol {q(name)} {names} (in_bom yes) (on_board yes) '
            + prop("Reference", "U" if name.startswith("MCP") else name[:1])
            + prop("Value", name) + prop("Footprint", footprint, hide=True)
            + prop("Description", description, hide=True) + graphics + '(embedded_fonts no))')


def symbols():
    stroke = '(stroke (width 0.254) (type default))'
    fill = '(fill (type background))'
    syms = {}
    g = f'(symbol "R_0_1" (rectangle (start -2.54 -1.016) (end 2.54 1.016) {stroke} {fill}))'
    g += '(symbol "R_1_1"' + pin(1, "~", "passive", -5.08, 0, 0) + pin(2, "~", "passive", 5.08, 0, 180) + ')'
    syms["R"] = symbol("R", g, "Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P7.62mm_Horizontal")
    for name in ["C", "CP"]:
        g = f'(symbol "{name}_0_1"'
        for x in [-0.635, 0.635]:
            g += f'(polyline (pts (xy {x} -2.54) (xy {x} 2.54)) {stroke} (fill (type none)))'
        if name == "CP":
            g += '(text "+" (at -2.54 3.81 0) ' + effects() + ')'
        g += ')'
        g += f'(symbol "{name}_1_1"' + pin(1, "+" if name == "CP" else "~", "passive", -5.08, 0, 0, 4.445)
        g += pin(2, "-" if name == "CP" else "~", "passive", 5.08, 0, 180, 4.445) + ')'
        syms[name] = symbol(name, g)
    for n in [2, 3]:
        name = f"Conn{n}"
        top = (n - 1) * 1.27
        g = f'(symbol "{name}_0_1" (rectangle (start -2.54 {top+2}) (end 2.54 {-top-2}) {stroke} {fill}))'
        g += f'(symbol "{name}_1_1"'
        for i in range(n):
            g += pin(i+1, "Pin_"+str(i+1), "passive", -5.08, top - 2.54*i, 0)
        g += ')'
        syms[name] = symbol(name, g, f"Connector_PinHeader_2.54mm:PinHeader_1x0{n}_P2.54mm_Vertical")
    syms["TP"] = symbol("TP", '(symbol "TP_0_1" (circle (center 0 1.27) (radius 1.27) '+stroke+' (fill (type none))))'
                        + '(symbol "TP_1_1"' + pin(1, "~", "passive", 0, 0, 90, 0) + ')',
                        "TestPoint:TestPoint_Pad_D1.0mm")
    syms["PWR_FLAG"] = symbol("PWR_FLAG", '(symbol "PWR_FLAG_0_1" (polyline (pts (xy 0 0) (xy -1.27 1.27) (xy 0 2.54) (xy 1.27 1.27) (xy 0 0)) '+stroke+' (fill (type none))))'
                              + '(symbol "PWR_FLAG_1_1"'+pin(1,"pwr", "power_out",0,0,90,0)+')')
    g = ''
    for unit, numbers in enumerate([(1, 2, 3), (7, 6, 5), (8, 9, 10), (14, 13, 12)], 1):
        out, minus, plus = numbers
        g += (f'(symbol "MCP6024_{unit}_1" (polyline (pts (xy -5.08 -5.08) (xy 5.08 0) (xy -5.08 5.08) (xy -5.08 -5.08)) {stroke} {fill})'
              + pin(plus, "+", "input", -10.16, 2.54, 0, 5.08)
              + pin(minus, "-", "input", -10.16, -2.54, 0, 5.08)
              + pin(out, "~", "output", 10.16, 0, 180, 5.08) + ')')
    g += '(symbol "MCP6024_5_1"' + pin(4, "VDD", "power_in", 0, 7.62, 270, 2.54) + pin(11, "VSS", "power_in", 0, -7.62, 90, 2.54) + ')'
    syms["MCP6024"] = symbol("MCP6024", g, "Package_DIP:DIP-14_W7.62mm", "MCP6024-E/P PDIP-14; Microchip 20001685 pin map")
    g = f'(symbol "MCP1700_0_1" (rectangle (start -7.62 5.08) (end 7.62 -5.08) {stroke} {fill}))'
    g += '(symbol "MCP1700_1_1"'+pin(2,"VIN","power_in",-12.7,0,0,5.08)+pin(3,"VOUT","power_out",12.7,0,180,5.08)+pin(1,"GND","power_in",0,-10.16,90,5.08)+')'
    syms["MCP1700"] = symbol("MCP1700", g, "Package_TO_SOT_THT:TO-92_Inline", "MCP1700-3002E/TO: 1=GND 2=VIN 3=VOUT")
    return syms


LIB = symbols()


class Sheet:
    def __init__(self, name, title, page):
        self.name, self.title, self.page = name, title, page
        self.uuid = uid(name)
        self.items, self.used, self.locations = [], set(), {}

    def add(self, text):
        self.items.append(text)

    def text(self, text, x, y, size=1.2):
        self.add(f'(text {q(text)} (at {x} {y} 0) {effects(size, "(justify left bottom)")} (uuid {q(uid(self.name+text))}))')

    def wire(self, a, b):
        a, b = tuple(map(snap, a)), tuple(map(snap, b))
        if a == b:
            return
        self.add(f'(wire (pts (xy {a[0]:.4f} {a[1]:.4f}) (xy {b[0]:.4f} {b[1]:.4f})) (stroke (width 0) (type default)) (uuid {q(uid(self.name+str(a)+str(b)))}))')

    def route(self, *pts):
        for a, b in zip(pts, pts[1:]):
            self.wire(a, b)

    def dot(self, point):
        point = tuple(map(snap, point))
        self.add(f'(junction (at {point[0]} {point[1]}) (diameter 0) (color 0 0 0 0) (uuid {q(uid(self.name+"junction"+str(point)))}))')

    def label(self, net, point, global_=False, angle=0):
        point = tuple(map(snap, point))
        kind = 'global_label' if global_ else 'label'
        shape = '(shape bidirectional)' if global_ else ''
        justify='(justify left bottom)' if angle==0 else '(justify right bottom)'
        self.add(f'({kind} {q(net)} {shape} (at {point[0]:.4f} {point[1]:.4f} {angle}) {effects(1.0,justify)} (uuid {q(uid(self.name+net+str(point)))}))')

    def comp(self, ref, kind, x, y, angle=0, unit=1):
        x, y = snap(x), snap(y)
        self.used.add(kind)
        part = PARTS.get(ref, {})
        value = part.get('value', 'PWR_FLAG')
        body = LIB[kind]
        import re
        fp = re.search(r'\(property "Footprint" "([^"]*)"', body).group(1)
        ident = uid(self.name+ref+str(unit))
        path = '/' + uid('drinkwatch') + (('/'+uid('filter-sheet')) if self.page == 2 else '')
        bom = 'no' if ref.startswith('#') else 'yes'
        if kind in ['R','C','CP']:
            if angle in [90,270]:
                properties = prop('Reference',ref,x+5.08,y-2.54,angle=90,justify='(justify left)')+prop('Value',value,x+5.08,y+2.54,angle=90,justify='(justify left)')
            else:
                properties = prop('Reference',ref,x,y-5.08)+prop('Value',value,x,y+5.08)
        elif kind=='MCP6024' and unit<5:
            properties=prop('Reference',ref,x,y-10.16)+prop('Value',value,x,y-6.35)
        else:
            properties=prop('Reference',ref,x+2.54,y-8.89)+prop('Value',value,x+2.54,y+8.89,hide=ref.startswith('#'))
        self.add(f'(symbol (lib_id "Drinkwatch:{kind}") (at {x} {y} {angle}) (unit {unit}) '
                 f'(in_bom {bom}) (on_board {bom}) (dnp no) (uuid {q(ident)}) '
                 + properties
                 + prop('Footprint', fp, x, y, True)
                 + f'(instances (project "drinkwatch" (path {q(path)} (reference {q(ref)}) (unit {unit})))))')
        if kind in ['R','C','CP']:
            pins = {1:(-5.08,0), 2:(5.08,0)}
        elif kind.startswith('Conn'):
            n = int(kind[-1]); pins = {i+1:(-5.08,(n-1)*1.27-2.54*i) for i in range(n)}
        elif kind in ['TP','PWR_FLAG']:
            pins = {1:(0,0)}
        elif kind == 'MCP1700':
            pins = {2:(-12.7,0),3:(12.7,0),1:(0,-10.16)}
        elif unit == 5:
            pins = {4:(0,7.62),11:(0,-7.62)}
        else:
            out,minus,plus = [(1,2,3),(7,6,5),(8,9,10),(14,13,12)][unit-1]
            pins = {out:(10.16,0),minus:(-10.16,-2.54),plus:(-10.16,2.54)}
        rad = math.radians(angle)
        for num, (px,py) in pins.items():
            self.locations[ref,num] = (round(x+px*math.cos(rad)-py*math.sin(rad),4), round(y-px*math.sin(rad)-py*math.cos(rad),4))
        return {num:self.locations[ref,num] for num in pins}

    def assign(self, ref, mapping):
        for pin_,net in mapping.items():
            key = f'{ref}.{pin_}'
            if key in EXPECTED:
                raise ValueError('Duplicate assignment '+key)
            EXPECTED[key] = net

    def stub(self, point, net, dx=0, dy=5.08, global_=True):
        end = (round(point[0]+dx,4),round(point[1]+dy,4))
        self.wire(point,end)
        self.label(net,end,global_,180 if dx<0 else 0)

    def passive_labels(self, ref, kind, x, y, nets, angle=270):
        p = self.comp(ref,kind,x,y,angle)
        self.assign(ref,dict(zip([1,2],nets)))
        if angle == 270:
            self.stub(p[1],nets[0],dy=-3.81)
            self.stub(p[2],nets[1],dy=3.81)
        else:
            self.stub(p[1],nets[0],dx=-5.08,dy=0)
            self.stub(p[2],nets[1],dx=5.08,dy=0)

    def follower(self, ref, unit, x, y, input_net, output_net):
        p = self.comp(ref,'MCP6024',x,y,unit=unit)
        out,minus,plus = [(1,2,3),(7,6,5),(8,9,10),(14,13,12)][unit-1]
        self.assign(ref,{out:output_net,minus:output_net,plus:input_net})
        self.stub(p[plus],input_net,dx=-7.62,dy=0)
        self.route(p[minus],(x-15.24,y+2.54),(x-15.24,y+15.24),(x+20.32,y+15.24),(x+20.32,y),p[out])
        self.stub((x+20.32,y),output_net,dx=5.08,dy=0)
        self.dot((x+20.32,y))

    def testpoint(self, ref, net, x,y):
        p = self.comp(ref,'TP',x,y)
        self.assign(ref,{1:net})
        self.stub(p[1],net,dy=5.08)

    def write(self):
        lib = ''.join(LIB[k].replace('(symbol '+q(k), '(symbol '+q('Drinkwatch:'+k),1) for k in sorted(self.used))
        head = (f'(kicad_sch (version 20250114) (generator "eeschema") (generator_version "10.0") '
                f'(uuid {q(self.uuid)}) (paper "A3") (title_block (title {q(self.title)}) (date "2026-12-26") (rev "B") '
                '(comment 1 "Prototype - bench validation required")) (lib_symbols '+lib+')\n')
        (HW/(self.name+'.kicad_sch')).write_text(head+'\n'.join(self.items)+'\n(embedded_fonts no))\n',encoding='utf-8')


def gain(sheet, unit, cx, cy, cap, bias, rg, cg, rf, cf, source, target, prefix):
    p = sheet.comp('U1','MCP6024',cx,cy,unit=unit)
    out,minus,plus = [(1,2,3),(7,6,5)][unit-1]
    sheet.assign('U1',{out:target,minus:prefix+'_MINUS',plus:prefix+'_PLUS'})
    c = sheet.comp(cap,'C',cx-80,cy-2.54)
    sheet.assign(cap,{1:source,2:prefix+'_PLUS'})
    sheet.stub(c[1],source,dx=-7.62,dy=0)
    sheet.wire(c[2],p[plus])
    sheet.label(prefix+'_PLUS',(cx-45,cy-2.54))
    r = sheet.comp(bias,'R',cx-35,cy-22.86,270)
    sheet.assign(bias,{1:'VREF',2:prefix+'_PLUS'})
    sheet.stub(r[1],'VREF',dy=-3.81)
    sheet.route(r[2],(cx-35,cy-2.54))
    sheet.dot((cx-35,cy-2.54))
    xminus, xout = cx-20.32,cx+20.32
    sheet.route(p[minus],(xminus,cy+2.54),(xminus,cy+40.64))
    rr = sheet.comp(rg,'R',xminus,cy+45.72,270)
    cc = sheet.comp(cg,'CP',xminus,cy+66.04,270)
    sheet.assign(rg,{1:prefix+'_MINUS',2:prefix+'_RC'})
    sheet.assign(cg,{1:prefix+'_RC',2:'GND'})
    sheet.label(prefix+'_MINUS',(xminus,cy+30.48))
    sheet.label(prefix+'_RC',rr[2])
    sheet.wire(rr[2],cc[1]); sheet.stub(cc[2],'GND',dy=3.81)
    for ref,kind,yy in [(rf,'R',cy+30.48),(cf,'C',cy+15.24)]:
        pp=sheet.comp(ref,kind,cx,yy)
        sheet.assign(ref,{1:prefix+'_MINUS',2:target})
        sheet.wire((xminus,yy),pp[1]);sheet.wire(pp[2],(xout,yy))
        sheet.dot((xminus,yy));sheet.dot((xout,yy))
    sheet.route(p[out],(xout,cy),(xout,cy+30.48))
    sheet.stub((xout,cy),target,dx=6.35,dy=0)
    sheet.dot((xout,cy))


def sallen(sheet, ref,unit,cx,cy,r1,r2,c1,c2,source,target,tag):
    p=sheet.comp(ref,'MCP6024',cx,cy,unit=unit)
    out,minus,plus=[(1,2,3),(7,6,5),(8,9,10),(14,13,12)][unit-1]
    sheet.assign(ref,{out:target,minus:target,plus:tag+'_PLUS'})
    a=sheet.comp(r1,'R',cx-105,cy-2.54);b=sheet.comp(r2,'R',cx-65,cy-2.54)
    sheet.assign(r1,{1:source,2:tag+'_MID'});sheet.assign(r2,{1:tag+'_MID',2:tag+'_PLUS'})
    sheet.stub(a[1],source,dx=-6.35,dy=0)
    sheet.wire(a[2],b[1]);sheet.wire(b[2],p[plus])
    mid=(cx-85,cy-2.54);xo=cx+20.32
    sheet.label(tag+'_MID',mid)
    sheet.label(tag+'_PLUS',(cx-40,cy-2.54))
    c=sheet.comp(c1,'C',cx-50,cy-30.48)
    sheet.assign(c1,{1:tag+'_MID',2:target})
    sheet.route(mid,(mid[0],cy-30.48),c[1]);sheet.route(c[2],(xo,cy-30.48),(xo,cy),p[out])
    sheet.dot(mid)
    cp=sheet.comp(c2,'C',cx-40,cy+25.4,270)
    sheet.assign(c2,{1:tag+'_PLUS',2:'GND'})
    sheet.wire((cx-40,cy-2.54),cp[1]);sheet.stub(cp[2],'GND',dy=3.81)
    sheet.dot((cx-40,cy-2.54))
    sheet.route(p[minus],(cx-15.24,cy+2.54),(cx-15.24,cy+40.64),(xo,cy+40.64),(xo,cy))
    sheet.stub((xo,cy),target,dx=6.35,dy=0);sheet.dot((xo,cy))


def generate():
    HW.mkdir(parents=True,exist_ok=True)
    (HW/'Drinkwatch.kicad_sym').write_text('(kicad_symbol_lib (version 20241209) (generator "kicad_symbol_editor")\n'+'\n'.join(LIB.values())+'\n)\n')
    (HW/'sym-lib-table').write_text('(sym_lib_table (version 7) (lib (name "Drinkwatch") (type "KiCad") (uri "${KIPRJMOD}/Drinkwatch.kicad_sym") (options "") (descr "Project-local Rev B prototype symbols")))\n')
    root=Sheet('drinkwatch','Drinkwatch Rev B - MDU2000 power and IF gain',1)
    child=Sheet('filters','Drinkwatch Rev B - analog anti-alias filters and ADC',2)
    root.text('MDU2000 C933801 | 3.0 V CW | nominal 70 dB, 3-80 Hz | digital 100/120 Hz notch',20,20,1.6)
    root.text('Prototype: verify module terminals; J1 numbering is NOT the module pinout. No PCB has been laid out.',20,28)
    root.text('3.0 V sensor regulator and supply bypassing',20,38,1.4)
    u=root.comp('U3','MCP1700',100,55);root.assign('U3',{1:'GND',2:'5V',3:'SENSOR_3V'})
    root.stub(u[2],'5V',dx=-7.62,dy=0);root.stub(u[3],'SENSOR_3V',dx=7.62,dy=0);root.stub(u[1],'GND')
    for ref,kind,x,net in [('C10','CP',25,'5V'),('C11','C',60,'5V'),('C12','C',140,'SENSOR_3V'),('C13','C',180,'SENSOR_3V'),('C14','CP',220,'SENSOR_3V')]:
        root.passive_labels(ref,kind,x,82,[net,'GND'])
    root.text('Buffered 2.5 V reference',245,38,1.4)
    r1=root.comp('R1','R',255,53,270);r2=root.comp('R2','R',255,93,270)
    root.assign('R1',{1:'5V',2:'BIAS_RAW'});root.assign('R2',{1:'BIAS_RAW',2:'GND'})
    root.stub(r1[1],'5V',dy=-3.81);root.wire(r1[2],r2[1]);root.stub(r2[2],'GND')
    root.label('BIAS_RAW',(255,72.46),global_=True)
    root.passive_labels('C3','CP',285,103,['BIAS_RAW','GND'])
    root.follower('U1',3,305,75,'BIAS_RAW','VREF')
    root.comp('U1','MCP6024',360,65,unit=5);root.assign('U1',{4:'5V',11:'GND'})
    root.stub(root.locations['U1',4],'5V',dy=-3.81);root.stub(root.locations['U1',11],'GND')
    root.passive_labels('C4','C',390,65,['5V','GND'])
    for ref,x,nets in [('J1',45,{1:'SENSOR_3V',2:'SENSOR_IF',3:'GND'}),('J2',150,{1:'5V',2:'GND',3:'ADC_OUT'})]:
        p=root.comp(ref,'Conn3',x,117);root.assign(ref,nets)
        for num,net in nets.items():root.stub(p[num],net,dx=-10.16,dy=0)
    root.text('J1: sensor lead connector',20,102)
    root.text('J2: Uno 5 V / GND / A0',115,102)
    for i,net in enumerate(['5V','GND']):
        ref=f'#FLG0{i+1}';p=root.comp(ref,'PWR_FLAG',350+35*i,108);root.assign(ref,{1:net});root.stub(p[1],net)
    root.text('Stage A: high-impedance AC input, ~57 V/V',20,142,1.3)
    root.text('Stage B: AC coupling, ~57 V/V',195,142,1.3)
    gain(root,1,125,164,'C1','R3','R4','C2','R5','C5','SENSOR_IF','A_OUT','A')
    gain(root,2,300,164,'C6','R6','R7','C7','R8','C8','A_OUT','AMP_OUT','B')
    for ref,net,x in [('TP1','SENSOR_3V',25),('TP2','VREF',75),('TP3','A_OUT',125),('TP4','AMP_OUT',175),('TP7','GND',225),('TP8','5V',315)]:
        root.testpoint(ref,net,x,247)
    root.text('C1/C6: non-polar. C2/C7: positive toward R4/R7. Use measured filter capacitors.',20,269)
    root.add(f'(sheet (at 345 215) (size 45 20) (stroke (width 0.1524) (type default)) (fill (color 0 0 0 0)) (uuid {q(uid("filter-sheet"))}) '
             + prop('Sheetname','Anti-alias and ADC',345,212) + prop('Sheetfile','filters.kicad_sch',345,239)
             + f'(instances (project "drinkwatch" (path {q("/"+root.uuid)} (page "2")))))')
    child.text('Four-pole analog anti-alias filter (~150 Hz) | buffered ADC output | firmware notch required',20,20,1.6)
    child.text('Signal path: AMP_OUT -> low-Q section -> high-Q section -> buffer -> R13/C19 -> ADC_OUT',20,29)
    child.text('Sallen-Key low-Q section: Q ~0.548',20,40,1.3)
    child.text('Sallen-Key high-Q section: Q ~1.304',205,40,1.3)
    sallen(child,'U1',4,145,80,'R9','R10','C15','C16','AMP_OUT','LP1_OUT','LP1')
    sallen(child,'U2',1,330,80,'R11','R12','C17','C18','LP1_OUT','LP2_OUT','LP2')
    child.text('ADC driver, isolation and charge reservoir',20,147,1.3)
    child.follower('U2',2,100,172,'LP2_OUT','ADC_DRIVE')
    r=child.comp('R13','R',175,172);child.assign('R13',{1:'ADC_DRIVE',2:'ADC_OUT'})
    child.stub(r[1],'ADC_DRIVE',dx=-7.62,dy=0);child.stub(r[2],'ADC_OUT',dx=7.62,dy=0)
    child.passive_labels('C19','C',220,185,['ADC_OUT','GND'])
    p=child.comp('J3','Conn2',285,172);child.assign('J3',{1:'ADC_OUT',2:'GND'})
    child.stub(p[1],'ADC_OUT',dx=-10.16,dy=0);child.stub(p[2],'GND',dx=-10.16,dy=0)
    child.text('J3: analog output / GND',255,150)
    child.comp('U2','MCP6024',340,166,unit=5);child.assign('U2',{4:'5V',11:'GND'})
    child.stub(child.locations['U2',4],'5V',dy=-3.81);child.stub(child.locations['U2',11],'GND')
    child.passive_labels('C9','C',380,166,['5V','GND'])
    child.text('Unused amplifiers: stable followers at VREF; leave outputs unloaded',20,219)
    child.follower('U2',3,75,240,'VREF','SPARE_C')
    child.follower('U2',4,185,240,'VREF','SPARE_D')
    child.testpoint('TP5','LP2_OUT',285,240);child.testpoint('TP6','ADC_OUT',350,240)
    child.text('1 ksample/s Uno ADC; two firmware notches at 100 Hz (50 Hz mains) or 120 Hz (60 Hz mains).',20,269)
    root.write();child.write()
    project={'meta':{'filename':'drinkwatch.kicad_pro','version':1},'text_variables':{'REVISION':'B','STATUS':DESIGN['status']}}
    (HW/'drinkwatch.kicad_pro').write_text(json.dumps(project,indent=2)+'\n')
    (ROOT/'hardware/expected-connections.json').write_text(json.dumps(EXPECTED,indent=2,sort_keys=True)+'\n')
    columns=['References','Quantity','Value / MPN','Category','Specification']
    with (ROOT/'hardware/bom.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.writer(f);w.writerow(columns)
        for part in DESIGN['components']:
            w.writerow([', '.join(part['refs']),len(part['refs']),part['value'],part['category'],part['spec']])
    lines=['# Rev B bill of materials','',DESIGN['status']+'. Values match `design.json` and the generated schematic.','',
           '| References | Qty | Value / MPN | Specification |','| --- | ---: | --- | --- |']
    for p in DESIGN['components']:
        lines.append(f"| {', '.join(p['refs'])} | {len(p['refs'])} | {p['value']} | {p['spec']} |")
    lines += ['', '## Additional assembly items', '',
              '| Qty | Item |', '| ---: | --- |',
              '| 1 | MDU2000 C933801 sensor (3.0 V, 10.587 GHz) |',
              '| 1 | Arduino Uno R3 / ATmega328P at 16 MHz and USB cable |',
              '| 2 | Optional quality DIP-14 IC sockets |',
              '| 1 | Soldered prototype board or custom PCB after layout review |',
              '| As needed | Short screened sensor leads, ground connections, headers/mating connectors and capacitor adapters |',
              '', 'Use 1% resistors and <=2% stable film/C0G filter capacitors. Select C2/C7 by measurement.',
              'C11/C12 must retain >=1 uF at operating bias; do not substitute an arbitrary electrolytic.',
              'Capacitor body sizes/lead pitches must be selected before PCB layout; their footprints are intentionally unassigned.',
              'IC, resistor, header and test-point footprints are assigned as construction references, not a finished PCB.',
              'See `../docs/assembly.md` for connector and test-point assignments. No quantities include spares.', '']
    (ROOT/'hardware/bom.md').write_text('\n'.join(lines),encoding='utf-8')
    print(f'Generated Rev B: 2 schematic sheets, local symbol library, {len(PARTS)} components, BOM and expected pin nets.')


if __name__ == '__main__':
    generate()
