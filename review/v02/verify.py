"""Verify pinned packages, recorded loads and observations. No model calls or network."""
import csv
import json
from hashlib import sha256
from pathlib import Path
from statistics import median
from zipfile import ZipFile
from measure import digest

here = Path(__file__).resolve().parent
root = here.parents[1]


def load(name):
    return json.loads((here / name).read_text())


def check_packages():
    for name in ('frozen.sha256', 'candidate.sha256', 'results.sha256'):
        for entry in (here / name).read_text().splitlines():
            expected, path = entry.split()
            # Historical source hashes refer to the frozen v0.2 package.
            if path.startswith('.agents/skills/'):
                with ZipFile(root / 'dist/ejj-context-discovery-v0.2.zip') as archive:
                    data = archive.read(path.removeprefix('.agents/skills/'))
            else:
                data = (root / path).read_bytes()
            assert sha256(data).hexdigest() == expected, path
    folder = 'ejj-context-discovery'
    files = ['SKILL.md', 'references/concept.md']
    content = {'A': {'start': ''}}
    for arm, version in [('B', '0.1'), ('C', '0.2')]:
        with ZipFile(root / f'dist/{folder}-v{version}.zip') as z:
            assert sorted(z.namelist()) == [f'{folder}/{f}' for f in files]
            content[arm] = {}
            for op, name in zip(('start', 'concept'), files):
                text = z.read(f'{folder}/{name}').decode()
                content[arm][op] = text
    meta = load('activation/registered.json')
    assert meta['enabled'] and meta['name'] == folder and meta['scope'] == 'repo'
    assert 'description: ' + meta['description'] in content['C']['start']
    for line in (here / 'activation/requests.jsonl').read_text().splitlines():
        probe = json.loads(line)
        explicit = probe['prompt'].startswith('$' + folder + ' ')
        assert probe['observed'] == [dict(description=True, full_skill=explicit, body=explicit, concept=False)]
    return content


def check_trials(content):
    tasks, key, judged = map(load, ('cases.json', 'key.json', 'judgments.json'))
    assert len(tasks) == 24 and tasks.keys() == key.keys() == judged.keys()
    rows = []
    for line in (here / 'observations.jsonl').read_text().splitlines():
        row = json.loads(line)
        case, arm = str(row['case']), row['arm']
        session = arm + str((int(case) - 1) // 3 + 1)
        assert row['session'] == session and row['group'] == tasks[case]['group']
        setup = row['setup']
        assert sum(e['action'] == 'start' for e in setup) == (int(case) % 3 == 1)
        for e in setup:
            text = content[arm][e['action']]
            assert digest(text) == e['sha256'] and len(text.encode()) == e['size']
        ops = row['attempts']
        assert len(ops) <= tasks[case]['cap'] and not any(e['error'] for e in ops)
        assert len({(e['action'], *e['args']) for e in ops}) == len(ops)
        assert not row['duplicates'] and not row['unseen']
        seen = set()
        units = len(key[case]['anchors'])
        for op in ops:
            assert op['after'] == (len(seen) == units)
            seen.update(op['matches'])
            assert all(1 <= i <= units for i in seen)
        assert set(range(1, units + 1)) - seen <= set(row['uncited'])
        judgment = judged[case]
        assert sorted(judgment['order']) == list('ABC')
        index = judgment['order'].index(arm)
        grades = ''.join(g[index] for g in judgment['grades'])
        assert len(grades) == 2 and set(grades) <= set('YGF')
        if grades == 'YY':
            assert row['status'] == key[case]['status']
        start = row['start_ms']
        assert row['end_ms'] >= start
        assert row['setup_ms'] == (start - setup[0]['ms'] if setup else 0)
        rows.append(dict(group=row['group'], case=int(case), arm=arm, judges=grades,
                         status=row['status'], units=units, loaded=len(seen),
                         cited=units - len(row['uncited']), reads=len(ops),
                         later=sum(e['after'] for e in ops), partial=sum(e['partial'] for e in ops),
                         empty=sum(e['empty'] for e in ops),
                         concepts=sum(e['action'] == 'concept' for e in setup),
                         setup_bytes=sum(e['size'] for e in setup),
                         case_bytes=row['prompt_bytes'] + sum(e['size'] for e in ops),
                         output_bytes=len(row['answer'].encode()), setup_ms=row['setup_ms'],
                         case_ms=row['end_ms'] - start))
    assert len(rows) == len({(r['case'], r['arm']) for r in rows}) == 72
    return sorted(rows, key=lambda z: (z['case'], z['arm']))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O to enable assertions')
    results = check_trials(check_packages())
    with (here / 'measurements.csv').open() as f:
        assert list(csv.DictReader(f)) == [{k: str(v) for k, v in row.items()} for row in results]
    for group in ('regular', 'tight', 'new', 'all'):
        for arm in 'ABC':
            selected = [r for r in results if r['arm'] == arm and group in ('all', r['group'])]
            totals = {k: sum(r[k] for r in selected) for k in list(results[0])[5:]}
            print(group, arm, sum(r['judges'] == 'YY' for r in selected), '/', len(selected),
                  'median case ms', median(r['case_ms'] for r in selected), totals)
