"""Reproduce the old consistency layer without loading the test suite on import."""
import json
import subprocess
from functools import lru_cache

from jsonschema import Draft202012Validator

from fixtures import ROOT, SKILL


# Original cross-record check from baseline/verify_design.py.
def cross(d):
 inp=d['input']
 names=['request',*inp.get('context',{}),*inp.get('evidence',{})]
 assert len(names)==len(set(names)) and sorted(names)==sorted(row['id'] for row in d['catalog'])
 needs={r['id'] for r in d['needs']}
 assert len(needs)==len(d['needs']) and all(set(r['refs'])<=set(names) for r in d['needs'])
 b=d['budget']
 assert len(d['lookups'])<=b['maxLookups'] and b['returnsUsed']<=b['maxReturns']
 assert all(r['need'] in needs for r in d['lookups'])
 r=d['review']
 assert r['revision']==d['revision'] and r['reviewer'] not in d['producers']
 assert set(r['affected'])<=needs and set(r['inspected'])<=set(names)


@lru_cache
def old_checks():
    if not __debug__:
        raise RuntimeError("Baseline requires Python assertions")
    schema = json.loads((ROOT / "docs/design/case.schema.json").read_text())
    return Draft202012Validator(schema), cross


def historical_result(case):
    schema, cross = old_checks()
    if not schema.is_valid(case):
        return "shape"
    try:
        cross(case)
    except (AssertionError, KeyError):
        return "consistency"
    if "graph" in case:
        packet = {"graph": case["graph"], "input": case["input"]}
        run = subprocess.run(["node", SKILL / "run.mjs"], input=json.dumps(packet),
                             text=True, capture_output=True)
        if run.returncode:
            if "Invalid intent packet" not in run.stderr:
                raise RuntimeError(run.stderr)
            return "helper"
    return "pass"
