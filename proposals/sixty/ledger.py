"""Derive both R1 ledgers. Run to check, --write to update."""
import json,sys
from pathlib import Path
from copy import deepcopy
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[1]))
from rubric.score import assess,load_inventory,read
meta,table=load_inventory()
p=read(HERE.parent/'compiler/change.json')
p['name']='Physical settlement and ordinary scalar division'
for e in [*p['add'].values(),*p['edits']]:
    if not e['ref'].startswith('../'):
        e['ref']='../compiler/'+e['ref']

def retire(ids,by,why,ref,partials=None):
    drop={k:list(table[k]['cases']) for k in ids.split()}
    for e in p['edits']:
        for k,cs in e['remove'].items():
            if k in drop:
                drop[k]=[c for c in drop[k] if c not in cs]
    p['claim'].extend(drop)
    p['edits'].append(dict(remove={**drop,**(partials or {})},by=by.split(),why=why,ref=ref))

def extend(**items):
    for k,v in items.items():
        p['extend'].setdefault(k.replace('_','.'),[]).append(v)

del p['add']['A.batch'],p['extend']['P.exceptional']
p['extend']['P.privateBlock']=['ordinary mass tests on listed readers','sparse ballot moments']
p['extend']['P.options']=['first market on half of the physical stock']
p['extend']['A.screen']=['fixed probe','four sets after physical repayment']
extend(A_refund='three physical payouts',P_refund='earliest payouts and sample separation',
       I_host='opposite slot for third prefix',I_near='three simultaneous swaps',
       A_moment='sample and payout pools',P_moment='three designated readers',
       P_list='constant coefficient after physical returns')
for e in p['edits']:
    if 'P.share' in e['remove']:
        e.update(by='A.screen P.settle P.refund I.stat'.split(),why='Every witness uses the actual unallocated piece. No statistic changes measure.',ref='refunds.md')
    if 'B.bite' in e['remove']:
        e.update(by=['A.screen','P.refund'],why='Four actual indicators give a measured return or show that the held piece covers restoration.',ref='refunds.md')
    if 'A.exceptional' in e['remove']:
        e.update(by='A.moment P.moment A.privateBlock P.privateBlock P.restart'.split(),why='No exceptional payment colors reach division. Use ordinary scalar extraction and the two half-rate colors for the final reserve.',ref='scalar.md')
    if 'I.density' in e['remove']:
        e['why']='The reference-held probe creates no density duty. The other uses are reviewed separately.'
    if 'A.dyadic' in e['remove']:
        e.update(why='Two-reader moment rounding of a constant fraction supplies the tolerance term. The halving variant is excluded.',ref='transfer.md')
retire('I.density I.rates P.exceptional','A.refund P.refund A.screen I.host I.near A.moment P.moment P.privateBlock P.restart',
       'After failed withdrawal pay pieces and retain the sample and third prefix. Other returns are physical. No exceptional rates, density floor or dependence on refund count reaches rounding or ballots.',
       'refunds.md',{k:['exceptional refunds'] for k in ('A.moment','P.moment')})
physical=deepcopy(p)
p['name']='Physical settlement and uniform placement search'
del p['extend']['A.fees'],p['extend']['B.mate']
for key,meaning,cases in [
    ('A.design','Decide the uniform site and precision conditions before cutting bases.',['site plan']),
    ('A.post','Choose debit names and a realizing permutation for each matching.',['trial','realization']),
    ('A.permute','Test all permutations for affordability and progress.',['funded','calibrated']),
    ('P.linear','Reduce quantified tests to finite comparisons.',['before bases','after bases']),
    ('P.design','Show the real transfer, probe and demand meet the numerical hypotheses.',['funded','calibrated'])]:
    p['add'][key]=dict(meaning=meaning,cases=cases,ref='stock.md')
for e in p['edits']:
    if 'A.joint' in e['remove']:
        e.update(by='A.post A.permute P.front P.repost A.support A.settle'.split(),why='The same posting and permutation test serve every profile. The threshold witness still needs both optimizations.',ref='stock.md')
retire('A.bits A.angle A.heads A.fees A.orient A.move B.comparable B.equal B.fixed B.mate B.heads',
       'A.design A.post A.permute P.linear P.design A.panel A.best I.nominate P.panel P.bits P.pack P.orient P.front P.heads P.topup P.head P.repost P.nominate',
       'One search over sites, posts and physical permutations replaces placement dispatches. Keep every proof constructing special witnesses.','stock.md')
extend(I_nominate='all sufficiently large posted leads',P_orient='common second sites for both layouts',
       P_front='realization at every possible matching',I_host='all sites disjoint from backup positions',
       P_signal='funded permutations',P_bulk='qualification at the smaller threshold',
       A_compare='all-pairs diagnostic and worst posted lead')
def costs(name,records=()):
    return dict(name=name,baseline=p['baseline'],restore=[],add={
        key:dict(meaning=desc,cases=[case],ref=ref) for key,desc,case,ref in records})
choice=costs('Independent realization and position arguments',[
    ('I.realize','Require a simultaneous realization protecting each holder and capping rival gains.','all matchings','stock.md'),
    ('P.positions','Prove the sign transition works in both modeled tables.','paired working slots','stock.md')])
strict=costs('Additional physical and numerical obligations',[
    ('P.sample','Count the sample and third prefix separately from repayment.','failed withdrawal','refunds.md'),
    ('A.scale','Count precision search independently from placement.','placement search','stock.md'),
    ('A.alternatives','Count both historical alternative-generation rules within the permutation search.','permutations','stock.md')])
dyadic=costs('Optional interval transfer')
dyadic['restore']=[dict(id=k,case='valuation transfer',why='Halving uses the old rule and proof.') for k in ('A.dyadic','P.dyadic')]
outputs={'physical.json':physical,'change.json':p,'placement.json':choice,'strict.json':strict,'dyadic.json':dyadic}

def test(plan,expected):
    r=assess(plan)
    assert r['net']==expected and not r['withheld']
    for e in [*plan['edits'],*plan['add'].values()]:
        assert (HERE/e['ref'].split('#')[0]).is_file(),e['ref']
    uses=0
    for k in r['retired']:
        for case in table[k]['cases']:
            layer=costs('Restore individual use')
            layer['restore'].append(dict(id=k,case=case,why='Last-use regression'))
            restored=assess(plan,[layer])
            assert restored['net']==expected-1 and restored['withheld']==[k]
            uses+=1
    print(plan['name'],len(r['retired']),uses,len(r['introduced']),expected,r['after'])

if __name__=='__main__':
    test(physical,44)
    test(p,50)
    assert assess(p,[choice])['net']==48
    assert assess(p,[choice,strict])['net']==45
    assert assess(physical,[dyadic])['net']==42
    for name,obj in outputs.items():
        target=HERE/name
        if sys.argv[1:]==['--write']:
            target.write_text(json.dumps(obj,indent=2,ensure_ascii=False)+'\n')
        assert read(target)==obj,name
