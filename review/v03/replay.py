"""Retrospective lookup feasibility check against a pinned local Flask checkout."""
import json
from pathlib import Path
from importlib.util import module_from_spec, spec_from_file_location
import subprocess
import sys

prior = Path(__file__).resolve().parents[1] / 'v02'
spec = spec_from_file_location('fixture', prior / 'q.py')
reader = module_from_spec(spec)
spec.loader.exec_module(reader)
repos = Path(sys.argv[1]).resolve()
flask = repos / 'flask'
if subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=flask, text=True).strip() != reader.revs['flask']:
    raise SystemExit('Use the pinned Flask revision')
if subprocess.check_output(['git', 'status', '--porcelain'], cwd=flask):
    raise SystemExit('Use a clean checkout')
reader.base = repos.parent
if repos.name != 'repos':
    raise SystemExit('Expected a repos directory containing flask/')
key = json.loads((prior / 'key.json').read_text())['18']['anchors']
rows = map(json.loads, (prior / 'observations.jsonl').read_text().splitlines())
first = next(r for r in rows if r['case'] == 18 and r['arm'] == 'B')['attempts'][0]['args']
second = [r'methods=\["options"\]|client\.open\(.*method="OPTIONS"', 'test_basic.py', '4']
seen = set()
for args in [first, second]:
    body, visible = reader.lookup(['flask'], 's', args)
    seen.update(f'{file}:{n}' for file, lines in visible.items() for n in lines)
    print(args, len(seen.intersection(key)), 'of', len(key), 'checkpoints visible')
if set(key) - seen:
    raise SystemExit('Missing ' + str(set(key) - seen))
