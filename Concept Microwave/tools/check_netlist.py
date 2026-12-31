"""Compare an actual KiCad XML export with intended component values and nets."""
import argparse
import json
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]


def check(path):
    xml = ET.parse(path).getroot()
    expected = json.loads((ROOT/'hardware/expected-connections.json').read_text())
    expected = {pin:net for pin,net in expected.items() if not pin.startswith('#')}
    actual = {n.attrib['ref']+'.'+n.attrib['pin']:net.attrib['name'].rsplit('/',1)[-1]
              for net in xml.find('nets') for n in net.findall('node')}
    errors = [f'{pin}: expected {net}, got {actual.get(pin)}' for pin,net in expected.items() if actual.get(pin)!=net]
    errors += [f'Unexpected pin: {pin}' for pin in actual.keys()-expected.keys()]
    values = {p.attrib['ref']:p.findtext('value') for p in xml.find('components')}
    design = json.loads((ROOT/'hardware/design.json').read_text())
    wanted = {r:p['value'] for p in design['components'] for r in p['refs']}
    for ref,value in wanted.items():
        if values.get(ref)!=value:errors.append(f'{ref}: value expected {value}, got {values.get(ref)}')
    if set(values)!=set(wanted):errors.append('Component reference set differs from BOM')
    if errors:raise AssertionError('\n'.join(errors))
    print(f'Netlist verified: {len(wanted)} components, {len(expected)} pins, including regulator and all op-amp units.')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('netlist',type=Path)
    check(parser.parse_args().netlist)
