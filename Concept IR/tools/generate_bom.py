"""Generate the IR procurement BOM. Quantities are evaluation supplies, not a PCB BOM."""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def render():
    design = json.loads((ROOT/'hardware/components.json').read_text(encoding='utf-8'))
    fields = ['id','group','part','manufacturer','one_pair','four_pair','unit','status','spec','gate','source_url']
    rows = []
    for item in design['items']:
        row = {field:item.get(field,'') for field in fields}
        row['source_url'] = design['sources'].get(item.get('source',''),'')
        rows.append(row)
    text = ['# IR concept - candidate component BOM', '',
            '**IR-0.1: procurement shortlist for experiments; not a released PCB/assembly BOM.**', '',
            'The one-pair column supports the first background-rejection experiment. The four-pair column is the TOTAL for a later four-pair evaluation, not an additional purchase quantity. Neither is a full-opening coverage claim.', '',
            'Check existing stock before buying. Candidate parts require the selection gates below; provisional passives are evaluation allowances. Zero-quantity deferred parts are not for purchase yet. Prices and supplier stock have not been checked.', '',
            '| ID | Part / material | One pair | Four pairs total | Unit | Status |',
            '| --- | --- | ---: | ---: | --- | --- |']
    for row in rows:
        part = '['+row['part']+']('+row['source_url']+')' if row['source_url'] else row['part']
        text.append(f"| {row['id']} | {part} | {row['one_pair']} | {row['four_pair']} | {row['unit']} | {row['status']} |")
    text += ['', '## Specifications and selection gates', '']
    for row in rows:
        text += [f"### {row['id']} - {row['part']}", '', row['spec']+'.', '', '**Before selection:** '+row['gate']+'.', '']
    text += ['## Purchase guidance', '',
             'Start with one emitter, one photodiode, one TIA channel and the controller. The OPA381 is a fine-pitch part: arrange a matching adapter/assembly method before ordering it. Keep its photodiode and feedback components on the same small receiver board.', '',
             'The controller has four analog inputs; the four-pair evaluation uses one per receiver. More receiver channels need a separate ADC/multiplexing review. TIA inputs must not be multiplexed casually.', '',
             'Use USB power initially. Battery, charger, final alert, optical filter, final connector family and final pod dimensions remain open. The original XIAO RP2040 and the Plus are different board variants.', '',
             'Assortments and material allowances do not represent fitted component counts. Feedback/compensation, reference and ADC interface values will be fixed during detailed circuit design.', '',
             'See [component selection](../docs/component-selection.md), [architecture](../docs/architecture.md) and [printing plan](../mechanical/printing-plan.md).', '']
    return rows, fields, '\n'.join(text)


def generate():
    rows,fields,markdown = render()
    with (ROOT/'hardware/bom.csv').open('w',encoding='utf-8',newline='') as output:
        writer=csv.DictWriter(output,fieldnames=fields)
        writer.writeheader();writer.writerows(rows)
    (ROOT/'hardware/bom.md').write_text(markdown,encoding='utf-8')
    print(f'Generated IR procurement BOM: {len(rows)} lines; one-pair and four-pair totals, with deferred items identified.')


if __name__=='__main__':
    generate()
