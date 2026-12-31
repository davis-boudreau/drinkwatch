"""Check IR procurement/requirements consistency and current local documentation links."""
import csv
import json
import math
from pathlib import Path
import re
from urllib.parse import unquote

from generate_bom import render

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parent


def validate():
    design=json.loads((ROOT/'hardware/components.json').read_text(encoding='utf-8'))
    requirements=json.loads((ROOT/'mechanical/requirements.json').read_text(encoding='utf-8'))
    ids=set();errors=[]
    for item in design['items']:
        if item['id'] in ids:errors.append('Duplicate BOM ID: '+item['id'])
        ids.add(item['id'])
        if item['status'] not in ['candidate','provisional','available','deferred']:
            errors.append('Unknown selection status: '+item['id'])
        for stage in ['one_pair','four_pair']:
            if not isinstance(item[stage],int) or item[stage]<0:
                errors.append('Invalid quantity: '+item['id'])
        if item['four_pair']<item['one_pair']:errors.append('Stage totals decrease: '+item['id'])
        if item['status'] in ['available','deferred'] and (item['one_pair'] or item['four_pair']):
            errors.append('Existing/deferred item has a purchase quantity: '+item['id'])
        if item.get('source') and item['source'] not in design['sources']:
            errors.append('Missing source: '+item['id'])
        if not item['gate']:errors.append('Missing selection gate: '+item['id'])
    if design['evaluation_pairs']!=4:errors.append('Update staged BOM and acquisition plan before changing evaluation pair count')
    if design['supply_v']!=3.3:errors.append('Review controller/ADC interfaces before changing supply domain')
    rows,fields,markdown=render()
    if (ROOT/'hardware/bom.md').read_text(encoding='utf-8')!=markdown:
        errors.append('BOM Markdown is stale; run generate_bom.py')
    with (ROOT/'hardware/bom.csv').open(encoding='utf-8',newline='') as source:
        reader=csv.DictReader(source);actual=list(reader)
        expected=[{key:str(row[key]) for key in fields} for row in rows]
        if reader.fieldnames!=fields or actual!=expected:errors.append('BOM CSV is stale')
    glass=requirements['glass']
    for bound in ['minimum','maximum']:
        if not math.isclose(glass[bound+'_diameter_in']*25.4,glass[bound+'_diameter_mm'],abs_tol=1e-6):
            errors.append('Incorrect inch/mm glass conversion: '+bound)
    if not 0<glass['minimum_diameter_mm']<glass['maximum_diameter_mm']:
        errors.append('Invalid glass size range')
    if not requirements['filament']['user_owned']:errors.append('Reconcile existing filament in BOM')
    # Historical configuration snapshots and app/build internals are not current docs.
    skipped={'.git','.history','build','__pycache__','archive-metadata'}
    for path in REPO.rglob('*.md'):
        if any(part in skipped for part in path.relative_to(REPO).parts):continue
        text=path.read_text(encoding='utf-8')
        for target in re.findall(r'\]\((<[^>]+>|[^)]+)\)',text):
            target=unquote(target.strip().removeprefix('<').removesuffix('>').split('#')[0])
            if not target or '://' in target or target.startswith('mailto:'):continue
            if not (path.parent/target).exists():errors.append(f'Broken link: {path.relative_to(REPO)} -> {target}')
    if not (REPO/'Concept Microwave/hardware/drinkwatch/drinkwatch.kicad_sch').is_file():
        errors.append('Preserved microwave schematic missing')
    if not (ROOT/'mechanical/concepts/expandable-rim-v1.png').is_file():
        errors.append('IR concept illustration missing')
    if errors:raise SystemExit('\n'.join(errors))
    print(f'IR checks passed: {len(ids)} BOM lines, staged procurement/status, glass conversions, generated BOM, illustration and local links.')
    lo=glass['minimum_diameter_mm'];hi=glass['maximum_diameter_mm']
    print(f'Glass circumference references: {math.pi*lo:.2f}-{math.pi*hi:.2f} mm; delta {math.pi*(hi-lo):.2f} mm; whole-ring extension {100*(hi/lo-1):.2f}%.')


if __name__=='__main__':
    validate()
