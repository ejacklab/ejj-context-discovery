"""Compute per-case observations from the test reader's JSONL files. No model calls."""
from pathlib import Path
import hashlib
import json
import re
import sys


def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()


def citations(text):
    for path, lo, hi in re.findall(r'([\w./-]+):(\d+)(?:-(\d+))?', text.splitlines()[0]):
        for line in range(int(lo), int(hi or lo) + 1):
            yield f'{path}:{line}'


def observations(directory):
    cases = json.loads((directory / 'cases.json').read_text())
    key = json.loads((directory / 'key.json').read_text())
    for path in sorted((directory / 'run').glob('*.jsonl')):
        arm = path.stem[0]
        events = list(map(json.loads, path.read_text().splitlines()))
        for end in (r for r in events if r['action'] == 'end'):
            idx = str(end['case'])
            task, expected = cases[idx], key[idx]
            ev = [r for r in events if r['case'] == end['case']]
            start = next(r for r in ev if r['action'] == 'case')
            assert task['prompt'] in start['body']
            anchors = [set(k.split('|')) for k in expected['anchors']]
            seen, attempts, setup = set(), [], []
            for e in ev:
                item = dict(ms=e['ms'], size=len(e['body'].encode()), sha256=digest(e['body']))
                if e['action'] in ('start', 'concept'):
                    setup.append(dict(item, action=e['action']))
                if 'visible' not in e:
                    continue
                assert all(p.split('/')[0] in task['roots'] for p in e['visible'])
                returned = {f'{p}:{n}' for p, ns in e['visible'].items() for n in ns}
                assert all(f'{line}: ' in e['body'] for line in returned)
                attempts.append(dict(item, action=e['action'], args=e['args'], error=e.get('error', False),
                                     empty=not returned, partial='\n[partial ' in e['body'],
                                     after=all(a & seen for a in anchors),
                                     matches=[j for j, a in enumerate(anchors, 1) if a & returned]))
                seen.update(returned)
            refs = set(citations(end['body']))
            identical = len(attempts) - len({(e['action'], *e['args']) for e in attempts})
            yield dict(case=int(idx), arm=arm, session=path.stem, group=task['group'],
                       setup=setup, attempts=attempts, status=end['status'], answer=end['body'],
                       start_ms=start['ms'], end_ms=end['ms'], setup_ms=start['ms'] - ev[0]['ms'],
                       prompt_bytes=len(start['body'].encode()), duplicates=identical,
                       uncited=[j for j, a in enumerate(anchors, 1) if not (a & seen & refs)],
                       unseen=sorted(refs - seen))


if __name__ == '__main__':
    for record in observations(Path(sys.argv[1])):
        print(json.dumps(record, ensure_ascii=False))
