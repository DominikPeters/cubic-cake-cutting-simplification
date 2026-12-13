"""Compose the physical R1 proposal. Run with --write to update the JSON files."""
from copy import deepcopy
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from rubric.score import assess, load_inventory, read

_, table = load_inventory()
parent = read(HERE.parent / 'physical/physical.json')
plan = deepcopy(parent)
plan['name'] = 'Direct support and one physical account'
for item in [*plan['add'].values(), *plan['edits']]:
    if not item['ref'].startswith('../'):
        item['ref'] = '../physical/' + item['ref']


def retire(keys, by, why, ref):
    remove = {k: list(table[k]['cases']) for k in keys.split()}
    for key in remove:
        assert key not in plan['extend'] and key not in plan['claim']
    plan['claim'].extend(remove)
    plan['edits'].append(dict(remove=remove, by=by.split(), why=why, ref=ref))


def obligation(meaning, ref, *cases):
    return dict(meaning=meaning, cases=list(cases), ref=ref)


def extend(key, *cases):
    plan['extend'].setdefault(key, []).extend(cases)


# The parent added the probe for three uses and extended the private rule once.
for key in ('A.probe', 'P.probe'):
    assert len(plan['add'].pop(key)['cases']) == 3
assert plan['extend'].pop('A.privatePay') == ['large price at entrance']
plan['extend']['A.screen'].remove('fixed probe')
plan['extend']['I.host'].remove('dedicated spare for both layouts')
plan['extend']['A.compare'] = ['compare both lists directly to one spare', 'numerical calibration terms']
plan['extend']['P.compare'] = ['telescope the spare readings', 'numerical calibration terms']
plan['add']['P.net'] = obligation(
    'Bound the net number of whole slots by the length of the rest of an opposed comparison.',
    'prices.md', 'valuation transfer', 'raw nomination')
plan['add']['P.omit'] = obligation(
    'The calibration term can be omitted from the physical exchange while retaining a signal.',
    'funding.md', 'conversion', 'nomination', 'funded move')
plan['add']['P.direct'].update(
    meaning='One equal grant pass on the rest of the current account preserves the matching, guards and measurements.',
    ref='settlement.md')
plan['add']['P.direct']['cases'].extend(['kept compensation', 'kept physical payouts'])
plan['add']['A.best']['cases'].extend(['price witness', 'neutral orientation', 'comparable cycles', 'fine angles'])
plan['add']['A.best']['ref'] = 'settlement.md'
plan['add']['P.repost'].update(cases=['neutral on the compensated account'], ref='settlement.md')
plan['add']['P.realize']['ref'] = 'prices.md'
for e in plan['edits']:
    if 'A.privatePay' in e['by']:
        e['by'].remove('A.privatePay')
        e['by'].extend(['A.support','A.pay'])
    if 'P.clip' in e['by']:
        e['by'].remove('P.clip')
        e['by'].append('P.net')
    if 'A.probe' in e['by']:
        e.update(by='A.compare P.compare P.omit A.signed P.signal I.host I.intact'.split(),
                 why='Use the recorded calibration value for conversion and nomination. Only actual arms are moved. No probe or later charge on its host is needed.',
                 ref='funding.md')
    if 'A.install' in e['remove']:
        e.update(ref='settlement.md', why='A single equal pass on the complement of the held piece preserves all proposed guards. No prescribed-edge verification payment is used.')
    if 'B.bite' in e['remove']:
        e.update(ref='settlement.md', why='The four screens give a measurement or imply the reuse inequality on the physical payout state.')

retire('B.equal B.fixed', 'A.panel P.panel A.bits P.bits A.fees P.front P.fixed A.compare P.compare',
       'The same raw comparisons, pair choices and block stop cover tied stock and zero calibration rows. Positivity when proving progress stays charged.', 'stock.md')
retire('B.clip P.clip', 'A.convert P.net P.list I.zero P.realize',
       'Use exact signed coefficients at all magnitudes. Opposed signs limit the net coefficient, including at a raw nomination.', 'prices.md')
retire('A.raise P.raise', 'A.support A.pay A.components B.split P.price P.dual P.component P.direct',
       'Price the original table. After an actual component stop is excluded, every surviving edge is in a low-loss matching. Verification is by the equal pass.', 'support.md')
retire('A.privatePay B.price', 'A.fit B.largePrice P.anchor A.reserve P.reserve A.best A.support A.pay P.signal I.signal',
       'Every first attainer supplies its own diagnostic independently of the maximum demand type. Both early and later payments remove all large raw slacks. No private list is designated.', 'settlement.md')
retire('B.funded', 'B.significant A.best A.support A.pay P.direct P.repost P.front P.nominate P.signal P.fixed',
       'After the single reuse test every remaining positive account offers all available alternatives together. Only the existence proof distinguishes signal sizes.', 'settlement.md')
extend('A.support', 'ordinary support on every candidate table')
extend('A.pay', 'one slack cutoff including both price uses')
extend('A.reserve', 'always extend with the chosen diagnostic')
extend('P.reserve', 'final attainer equality without demand type')
extend('P.dual', 'slack sum below the loss threshold on the surviving graph')
extend('P.component', 'component priority on raw slack successors')
extend('P.front', 'common threshold in compensated units')
extend('P.fixed', 'no small signal with any zero calibration row')
extend('A.settle', 'grant the complement of the inherited piece on the current account')
extend('P.settle', 'grant deviation on the whole account')
extend('A.signed', 'physical parts of a comparison against the spare')
extend('P.precision', 'weighted transfer tolerance and smaller failed-withdrawal cutoff')
extend('P.refund', 'preserve all proposed guards during physical repayment')
extend('P.list', 'signed counts with unbounded whole coefficients')
extend('P.bulk', 'all edge and certificate terms in a single score')
extend('P.blocks', 'extra public repayment seams on a retained lift')
extend('I.host', 'same spare for the two lists of a diagnostic')
extend('I.signal', 'bound from the actual reserve share')

change = deepcopy(plan)
parent_claims = set(parent['claim'])
assert set(change['claim']) - parent_claims == set('A.raise P.raise A.privatePay B.price B.funded B.clip P.clip B.equal B.fixed'.split())
assert set(parent['add']) - set(change['add']) == {'A.probe','P.probe'}
assert set(change['add']) - set(parent['add']) == {'P.omit','P.net'}
assert all('probe' not in key.lower() for cases in change['extend'].values() for key in cases)

# Exhibit the historical recount separately. It is deliberately absent from change.json.
plan['name'] += ' plus retrospective branch reclassification'
retire('B.rank B.terminal', 'A.best A.rank P.rank P.last P.bulk',
       'The parent already selects all of these alternatives by the same score without a rank or terminal success dispatch.', 'potential.md')
recount = plan

def layer(name):
    return dict(name=name, baseline=parent['baseline'], restore=[], add={})


strict = layer('Six stricter readings of the new changes')
strict['restore'] = [dict(id='A.privatePay',case='small price-funded tail',
                          why='Count the implicit guarantee of k private closures as a dedicated payment.')]
strict['add'] = {
    'P.cover': obligation('Charge the use of matching coverage to bound surviving edge loss separately.', 'support.md', 'raw successor'),
    'A.coefficient': obligation('Charge net signed coefficient arithmetic independently.', 'prices.md', 'list generation'),
    'A.virtual': obligation('Charge a numerical input to the spare comparison independently.', 'alignment.md', 'calibration terms'),
    'P.weak': obligation('Charge extension of the separation inequalities through zero independently.', 'stock.md', 'zero rows'),
    'P.keep': obligation('Charge preservation of guards across kept payouts independently.', 'settlement.md', 'physical repayment')
}


def check(p, expected):
    r = assess(p)
    assert r['net'] == expected and not r['withheld']
    for item in [*p['edits'], *p['add'].values(), *strict['add'].values()]:
        assert (HERE / item['ref'].split('#')[0]).is_file(), item['ref']
    count = 0
    for k in r['retired']:
        for use in table[k]['cases']:
            test = layer('Restore one original use')
            test['restore'].append(dict(id=k, case=use, why='One surviving use blocks the credit.'))
            restored = assess(p, [test])
            assert restored['net'] == expected - 1 and restored['withheld'] == [k]
            count += 1
    print(p['name'], len(r['retired']), count, len(r['introduced']), r['net'], r['after'])


if __name__ == '__main__':
    assert assess(parent)['net'] == 44
    check(change, 53)
    check(recount, 55)
    assert assess(change, [strict])['net'] == 47
    for name, data in [('change', change), ('recount', recount), ('strict', strict)]:
        path = HERE / (name + '.json')
        if '--write' in sys.argv:
            path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + '\n')
        assert read(path) == data, path
