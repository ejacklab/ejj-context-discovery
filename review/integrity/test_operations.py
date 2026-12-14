import unittest
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory
from fixtures import fixture, UPSTREAM
from operations import Ledger, route


class Operations(unittest.TestCase):
    def test_history(self):
        c = fixture('rev3')
        l = Ledger(c['caseId'], 4, 2)
        for i, record in enumerate(c['lookups']):
            row = record.copy()
            result = row.pop('result')
            if i == 2:
                l.validate_checkpoint(fixture('rev1'))
                l.reserve('R', 'return', 1, 'include duty')
                l.transition('R', 'sent')
                l.transition('R', 'done')
            k = str(i)
            l.reserve(k, 'lookup', 1 if i < 2 else 2, row)
            l.transition(k, 'sent')
            l.transition(k, 'done', result)
        l.validate_checkpoint(fixture('rev2'))
        l.validate_checkpoint(c)
        for field in ('maxReturns','maxLookups','returnsUsed'):
            bad = fixture('rev3')
            bad['budget'][field] = 0
            self.assertRaises(ValueError, l.validate_checkpoint, bad)
        for bad in ([], c['lookups'][::-1], c['lookups'][:-1]):
            self.assertRaises(ValueError, l.validate_checkpoint, dict(c, lookups=bad))

    def test_parallel(self):
        l = Ledger('A', 2, 1)
        for k in 'ab':
            l.reserve(k, 'lookup', 1, {'target': k})
        self.assertRaises(ValueError, l.reserve, 'c', 'lookup', 1, {})
        for k in 'ba':
            l.transition(k, 'sent')
        l.transition('a','done','found')
        l.transition('b','interrupted')
        c = dict(caseId='A', revision=1, lookups=[],
                 budget=dict(maxLookups=2, maxReturns=1, returnsUsed=0))
        self.assertRaises(ValueError, l.validate_checkpoint, c)
        l.transition('b','lost')
        for k in 'ab':
            self.assertRaises(ValueError, l.transition, k, 'done','found')
        c['lookups'] = [dict(target='b', result='unavailable', note='lost: no reliable result'),
                        dict(target='a', result='found')]
        l.validate_checkpoint(c)
        self.assertEqual(l.available('lookup'), 0)
        l.reserve('repair','return',1,'repair graph')
        l.transition('repair','sent')
        l.transition('repair','rejected')
        self.assertEqual(l.available('return'), 0)
        self.assertRaises(ValueError, l.reserve,'repair','return',1,'retry')

    def test_progress(self):
        with TemporaryDirectory() as tmp:
            subprocess.run(['node','--input-type=module','-e', """
import {createProgress,summarize} from './tools/progress.mjs'
import assert from 'node:assert/strict'
const p=createProgress(['a','b','c'], {file:process.argv[1]})
p.start('a')
p.start('b')
p.result('b','malformed')
p.skip('c')
assert.throws(()=>p.result('b','valid'))
const s=summarize(p.file)
assert.deepEqual(s.noResult,['a'])
assert.deepEqual(s.finished,[{id:'b',status:'malformed'}])
assert.deepEqual(s.skipped,['c'])
""", str(Path(tmp)/'attempts.jsonl')], cwd=UPSTREAM, check=True)

    def test_routes(self):
        def check(expect, phase='final', returns=1, lookups=1, **flags):
            self.assertEqual(route(phase, returns=returns, lookups=lookups, **flags), expect)
        check('FORWARD','coverage',returns=0,lead=True)
        check('LIMITED', returns=0,lead=True)
        check('DISCOVER', lookups=0,omission=True)
        check('STOP', lookups=0,omission=True,needs_read=True)
        check('DISCOVER', omission=True,graph_error=True)
        check('STOP', reviewer=False)
        check('STOP', returns=0,graph_error=True)
        check('REVISE', lookups=0,graph_error=True)
        check('ASK', choice=True,limit=True)
        check('RELEASE',lookups=0,returns=0)

    def test_retained_reuse(self):
        l = Ledger('A', 0, 1)
        self.assertEqual(route('coverage', returns=1, lookups=0, omission=True), 'DISCOVER')
        l.reserve('fix', 'return', 1, 'include already retained applicable rule')
        l.transition('fix','sent')
        l.transition('fix','done')
        l.validate_checkpoint(dict(caseId='A', revision=2, lookups=[],
                                   budget=dict(maxLookups=0, maxReturns=1, returnsUsed=1)))
