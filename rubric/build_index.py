#!/usr/bin/env python3
"""Build the browsable inventory for GitHub from the frozen CSV and proposal."""
from collections import Counter

from score import AXES, HERE, assess, load_inventory, read

PASS = HERE.parent / 'proposals' / 'pass30'
NAMES = {
    'core':'Payments and division',
    'stock':'Stock and placement',
    'schedule':'Trial schedule',
    'model':'Representatives and prices',
    'audit':'Verification and settlement',
    'progress':'Graph progress',
    'compile':'Physical division',
    'market':'Approximate allocation',
    'cost':'Query accounting',
}


def refs(spec):
    for ref in spec.split():
        stem, span = ref.split(':')
        anchor = '-'.join('L' + x for x in span.split('-'))
        yield f'[{stem} · {span}](../manuscript/sections/{stem}.tex#{anchor})'


def render():
    meta, table = load_inventory()
    edit = read(PASS / 'change.json')
    history = assess(edit)
    review = assess(edit, [read(PASS / 'review.json')])
    texts = (PASS / 'report.md').read_text(encoding='utf-8').splitlines()
    anchors = {s.split()[1]:i for i, s in enumerate(texts, 1) if s.startswith('# ') and s.split()[1].isdigit()}
    def section(ref):
        n = ref.split('§')[1]
        return f'[§{n}](../proposals/pass30/report.md#L{anchors[n]})'
    rows = [
        '# R1 inventory and proposed changes',
        '',
        'Each row costs one point, however many cases use it. The proposal is conditional. Select a source to inspect the experimental draft or a numbered section to read the proposed replacement.',
        '',
        '**ID origin** indicates how the identifier was recovered. The current descriptions, case boundaries and source links were reconstructed. An inferred identifier is a new name.',
        '',
        '**Change** follows the later proposal. “Withheld” marks a proposed retirement with an unresolved use. “Partial” and “extended” earn zero. All additions are charged in full.',
        '',
        '| Area | Rules | Branches | Roles | Handoffs | Arguments | Total |',
        '|---|---:|---:|---:|---:|---:|---:|',
    ]
    for area, name in NAMES.items():
        cnt = Counter(k[0] for k, v in table.items() if v['area'] == area)
        slug = name.lower().replace(' ', '-')
        rows.append(f'| [{name}](#{slug}) | ' + ' | '.join(str(cnt[k]) for k in AXES) + f' | {sum(cnt.values())} |')
    rows += ['| **Total** | ' + ' | '.join(str(meta['totals'][k]) for k in AXES) + f' | **{len(table)}** |','',
             '[New obligations](#new-obligations) · [Replacement arguments](#replacement-arguments) · [Counting rules](README.md)']
    changes = {k:section(item['ref']) for item in edit['edits'] for k in item['remove']}
    for area, name in NAMES.items():
        rows += ['', f'## {name}', '', '| ID and origin | Obligation | Cases | Source | Change |', '|---|---|---|---|---|']
        for k, v in table.items():
            if v['area'] != area:
                continue
            if k in review['withheld']:
                change = '**Withheld** ' + changes[k]
            elif k in history['retired']:
                change = 'Remove ' + changes[k]
            elif k in changes:
                change = 'Partial ' + changes[k]
            elif k in edit['extend']:
                change = 'Extended'
            else:
                change = 'Keep'
            origin = v['id_origin']
            rows.append(f'| `{k}` {origin} | {v["meaning"]} | {", ".join(v["cases"])} | {", ".join(refs(v["sources"]))} | {change} |')
    rows += ['', '## New obligations', '', '| ID | Obligation | Cases | Proposal |', '|---|---|---|---|']
    for k,v in edit['add'].items():
        rows.append(f'| `{k}` | {v["meaning"]} | {", ".join(v["cases"])} | {section(v["ref"])} |')
    rows += ['', '## Replacement arguments', '', 'The original cases covered by each edit appear in [change.json](../proposals/pass30/change.json). The [review note](../proposals/pass30/README.md) describes the neutral destination exception.', '',
             '| Proposal | Affected IDs | Replacement IDs | Argument to check |', '|---|---|---|---|']
    def ids(ks):
        return ', '.join(f'`{k}`' for k in ks)
    for item in edit['edits']:
        rows.append(f'| {section(item["ref"])} | {ids(item["remove"])} | {ids(item["by"])} | {item["why"]} |')
    return '\n'.join(rows) + '\n'


if __name__ == '__main__':
    (HERE/'INDEX.md').write_text(render(), encoding='utf-8')
