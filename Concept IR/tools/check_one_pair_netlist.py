"""Verify a KiCad XML export against the one-pair draft's values and pin nets."""
import argparse
import json
from pathlib import Path
import xml.etree.ElementTree as ET

HW = Path(__file__).resolve().parents[1] / 'hardware/one-pair'


def check(path):
    design = json.loads((HW / 'design.json').read_text(encoding='utf-8'))
    parts = design['components']
    root = ET.parse(path).getroot()
    expected = {f'{ref}.{pin}': net for ref, part in parts.items()
                for pin, net in part['pins'].items()}
    actual = {}
    isolated = {}
    for net in root.find('nets'):
        name = net.attrib['name']
        nodes = [f'{node.attrib["ref"]}.{node.attrib["pin"]}' for node in net.findall('node')]
        for node in nodes:
            if name.startswith('unconnected-'):
                isolated[node] = len(nodes)
            else:
                actual[node] = name.removeprefix('/')
    errors = [f'{pin}: expected {net}, got {actual.get(pin)}'
              for pin, net in expected.items() if actual.get(pin) != net]
    errors += [f'Unexpected connected pin: {pin}' for pin in actual.keys() - expected.keys()]
    expected_nc = {f'{ref}.{pin}' for ref, part in parts.items() for pin in part.get('no_connect', [])}
    if set(isolated) != expected_nc or any(count != 1 for count in isolated.values()):
        errors.append('NC pins are not individually isolated as specified')
    values = {p.attrib['ref']: p.findtext('value') for p in root.find('components')}
    if values != {ref: part['value'] for ref, part in parts.items()}:
        errors.append('Exported component references/values differ from design.json')
    if any(p.findtext('footprint') for p in root.find('components')):
        errors.append('Unexpected footprint assignment before package/layout review')
    # Electrical design invariants independent of symbol placement/route code.
    for pin, net in {'U1.2': 'SUM', 'U1.3': 'VREF', 'U1.4': 'GND', 'U1.6': 'TIA_OUT',
                     'U1.7': '+3V3', 'D2.1': 'SUM', 'D2.2': 'GND', 'Q1.1': 'GND',
                     'Q1.2': 'TX_BASE', 'Q1.3': 'TX_C', 'D1.1': 'TX_C', 'D1.2': 'LED_A',
                     'R7.1': 'SUM', 'R7.2': 'TIA_OUT', 'C5.1': 'SUM', 'C5.2': 'TIA_OUT',
                     'J1.3': 'TX_EN', 'J1.4': 'ADC0'}.items():
        if actual.get(pin) != net:
            errors.append(f'Circuit invariant failed: {pin} must connect to {net}')
    if errors:
        raise SystemExit('\n'.join(errors))
    print(f'One-pair netlist verified: {len(values)} components, {len(expected)} connected pins, '
          f'{len(expected_nc)} isolated NC pins; values, polarity and feedback topology match.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('netlist', type=Path)
    check(parser.parse_args().netlist)
