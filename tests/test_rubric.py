"""Reproducibility, last-use and anti-compression checks. Uses only Python's standard library."""
import csv
import hashlib
import json
import re
import subprocess
import sys
import unittest
from copy import deepcopy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'rubric'))
import score
import build_index
import build_live

PASS = ROOT / 'proposals' / 'pass30'


class TestRubric(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.meta, cls.inv = score.load_inventory()
        cls.historical = score.read(PASS / 'change.json')
        cls.strict = score.read(PASS / 'strict.json')
        cls.hold = score.read(PASS / 'review.json')

    def test_working_inventory(self):
        self.assertEqual(build_live.OUTPUT.read_text(encoding="utf-8"), build_live.render())

    def test_baseline(self):
        self.assertEqual(list(score.tally(self.inv).values()), [71, 42, 5, 29, 81])
        self.assertEqual(sum(len(x['cases']) for x in self.inv.values()), 366)
        self.assertEqual(sum(x['id_origin'] == 'inferred' for x in self.inv.values()), 19)
        self.assertEqual(self.meta['inventory_sha256'], 'd36aa86fe0699197362aa9ac8d2d6ffd1e5621b14e69832f79273d7a9390b70a')

    def test_snapshot_labels_and_axis_totals(self):
        with (PASS / 'historical-changes.csv').open(encoding='utf-8', newline='') as f:
            old = list(csv.reader(f))[1:]
        self.assertEqual(len(old), len(set(x[2] for x in old)))
        r = score.assess(self.historical)
        expected = {'Remove':r['retired'], 'Add':r['introduced']}
        self.assertEqual(set(x[1] for x in old), set(expected))
        for verb, ids in expected.items():
            self.assertEqual(sorted(x[2] for x in old if x[1] == verb), ids)
        self.assertEqual(list(r['saved'].values()), [15, 9, 0, 2, 9])
        self.assertEqual(list(r['after'].values()), [56, 33, 5, 27, 72])
        self.assertEqual(set(r['surviving_uses']), {'I.stat','I.fees','I.budget','P.cycle'})
        self.assertEqual(r['missing_reviews'], list(score.GATES))
        self.assertFalse(r['automatic_approval'])

    def test_sections(self):
        changes = self.historical
        by_id = {k:rec['ref'] for rec in changes['edits'] for k in rec['remove']}
        by_id.update({k:rec['ref'] for k, rec in changes['add'].items()})
        with (PASS / 'historical-changes.csv').open(encoding='utf-8', newline='') as f:
            cases = list(csv.reader(f))[1:]
        for num, action, ident, dimension in cases:
            self.assertEqual(by_id[ident], 'report.md §'+num)
            self.assertEqual(self.meta['axes'][ident[0]], dimension)
        self.assertEqual([sum((1 if a=='Remove' else -1) for m,a,_,_ in cases if int(m)==i)
                          for i in range(1,9)], [11,4,4,4,5,2,2,3])

    def test_sensitivity(self):
        for overlays, n in [([],35),([self.hold],34),([self.strict],30),
                            ([self.hold,self.strict],29),([self.strict,self.hold],29)]:
            r = score.assess(self.historical, overlays)
            self.assertEqual(r['net'],n)
            self.assertEqual(r['target_met_in_count'], n>=30)
            self.assertEqual(r['withheld'], ['A.deputy'] if self.hold in overlays else [])
        self.assertEqual(score.assess(self.historical,[self.hold])['surviving_uses']['A.deputy'],
                         ['neutral destination'])

    def test_every_removed_use_individually_blocks_its_item(self):
        for k in self.historical['claim']:
            for case in self.inv[k]['cases']:
                with self.subTest(item=k,case=case):
                    layer = dict(name='test',baseline=self.meta['inventory_sha256'],add={},
                                 restore=[dict(id=k,case=case,why='Unresolved example')])
                    r = score.assess(self.historical,[layer])
                    self.assertEqual(r['net'],34)
                    self.assertNotIn(k,r['retired'])
                    self.assertEqual(r['withheld'],[k])

    def test_partial_retirement(self):
        c = score.template(self.meta)
        c['edits'] = [dict(remove={'P.rank':['dense signed exchange']},
                           by=['P.strong'],why='Try counting certificates on dense exchanges.',ref='test')]
        c['claim']=['P.rank']
        r=score.assess(c)
        self.assertEqual(r['net'],0)
        self.assertEqual(r['withheld'],['P.rank'])
        self.assertEqual(r['surviving_uses']['P.rank'],['pendant placement'])

    def test_added_consumer_blocks_retirement(self):
        c=deepcopy(self.historical)
        c['extend']['B.single']=['new direct leaf']
        r=score.assess(c)
        self.assertEqual(r['withheld'],['B.single'])
        self.assertEqual(r['net'],34)

    def test_more_evidence_and_shorter_prose_earn_nothing(self):
        c = score.template(self.meta)
        c['evidence']={x:'test' for x in score.GATES}
        self.assertEqual(score.assess(c)['net'],0)
        self.assertFalse(score.assess(c)['automatic_approval'])
        c=deepcopy(self.historical)
        for e in c['edits']:
            e['why']='Shorter sentence.'
        self.assertEqual(score.assess(c)['net'],35)

    def test_same_cost_renaming_and_tradeoff(self):
        c=score.template(self.meta)
        c['add']['A.relabel']=dict(cases=['test'],meaning='Rename the algorithm.',ref='test')
        c['edits']=[dict(remove={'A.short':self.inv['A.short']['cases']},by=['A.relabel'],
                         why='Reword the direct solver.',ref='test')]
        c['claim']=['A.short']
        self.assertEqual(score.assess(c)['net'],0)
        c['add']['I.moved']=c['add'].pop('A.relabel')
        c['edits'][0]['by']=['I.moved']
        self.assertEqual(score.assess(c)['relation'],'trade-off')

    def test_invalid_input(self):
        for defect in ['invented use','duplicate edit','stale baseline','missing replacement','retired replacement',
                       'same name','duplicate claim','unacknowledged','empty reason','invalid axis','bad evidence']:
            with self.subTest(defect=defect):
                c=deepcopy(self.historical)
                x=c['edits'][0]
                if defect=='invented use': x['remove']['A.quota']=['fiction']
                if defect=='duplicate edit': c['edits'].append(x)
                if defect=='stale baseline': c['baseline']='obsolete'
                if defect=='missing replacement': x['by']=['A.missing']
                if defect=='retired replacement': x['by']=['A.quota']
                if defect=='same name': c['add']['A.quota']=c['add']['A.best']
                if defect=='duplicate claim': c['claim'].append('A.quota')
                if defect=='unacknowledged': c['claim'].remove('A.quota')
                if defect=='empty reason': x['why']=''
                if defect=='invalid axis': c['add']['X.foo']=c['add']['A.best']
                if defect=='bad evidence': c['evidence']['magic']='test'
                with self.assertRaises(ValueError):
                    score.assess(c)
        with self.assertRaises(ValueError):
            json.loads('{"x": 1, "x": 2}',object_pairs_hook=score.no_duplicates)
        with self.assertRaises(ValueError):
            score.assess(self.historical,[self.strict,self.strict])

    def test_index_up_to_date(self):
        self.assertEqual((ROOT/'rubric'/'INDEX.md').read_text(encoding='utf-8'), build_index.render())

    def test_coverage_exit(self):
        p=subprocess.run([sys.executable, str(ROOT/'rubric'/'score.py'), str(PASS/'change.json'),
                          '--require-coverage','--overlay',str(PASS/'review.json'),'--json'],
                         capture_output=True, text=True)
        self.assertEqual(p.returncode,1)
        self.assertEqual(json.loads(p.stdout)['withheld'],['A.deputy'])

    def test_patch_file_hashes(self):
        # Confirm that every named experimental file matches the saved patch.
        data=(ROOT/'archive'/'simpler-cubic.patch').read_bytes().decode('utf-8')
        rows=re.findall(r'^diff --git a/([^ ]+) b/[^\n]+\n(?:new file mode \d+\n)?index [0-9a-f]+\.\.([0-9a-f]+)',data,re.M)
        self.assertEqual(len(rows),13)
        for name, prefix in rows:
            path=ROOT / name.replace('latex/','manuscript/').replace('research/','checks/')
            body=path.read_bytes()
            blob=hashlib.sha1(b'blob '+str(len(body)).encode()+b'\0'+body).hexdigest()
            self.assertTrue(blob.startswith(prefix),name)


if __name__ == '__main__':
    unittest.main()
