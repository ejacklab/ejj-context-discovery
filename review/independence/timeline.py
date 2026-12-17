"""Validate the order of the coordinator's reports and print a Markdown timeline."""
import json
from pathlib import Path
from datetime import datetime

rows = [json.loads(line) for line in Path(__file__).with_name('events.jsonl').read_text().splitlines()]
deps = [(), (), (1,), (2,), (2,), (4,), (3,5), (6,), (7,), (8,)]
active, finished, tasks = set(), set(), set()
times = [datetime.fromisoformat(r['utc']) for r in rows]
assert times == sorted(times)
for r in rows:
    i, tag = r['id'], r['event']
    w = int(i[2:].split('.')[0])
    if tag == 'start':
        assert set(deps[w]) <= finished and w not in active | finished, r
        active.add(w)
    assert w in active, r
    if tag == 'result':
        assert i not in tasks and i in {f'EI{w}.{j}' for j in range(1,5)}, r
        tasks.add(i)
    if tag == 'complete':
        assert {f'EI{w}.{j}' for j in range(1,5)} <= tasks, r
        active.remove(w)
        finished.add(w)
print('# Evaluator independence · Progress log\n')
print(f'{len(finished)}/9 waves closed · {len(tasks)}/36 tasks reported · {len(rows)} events\n')
print('UTC times record coordinator reports, including grouped updates. A wave closes after its evidence is reviewed. Closing a wave does not approve the procedure. Artifact labels refer to the numbered v0.1 reports in [the index](../../docs/independence/README.md).\n')
print('| UTC | Task | Role | Report |\n| --- | --- | --- | --- |')
for t,r in zip(times,rows):
    print('|',t.strftime('%H:%M:%S'),'|',r['id'],'|',r['role'],'|',r['report'].replace('|','/'),'|')
