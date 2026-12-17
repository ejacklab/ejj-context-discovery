"""Offline comparison fixture. Copy this file, the inputs and release ZIPs to a scratch directory."""
import json
from pathlib import Path
import re
import subprocess
import sys
import time
from zipfile import ZipFile

base = Path(__file__).resolve().parent
cases = json.loads((base / 'cases.json').read_text())
revs = {r: h for h, r in (row.split() for row in (base / 'revisions.txt').read_text().splitlines())}


def package(arm, name):
    version = {'B': '0.1', 'C': '0.2'}[arm[0]]
    with ZipFile(base / f'ejj-context-discovery-v{version}.zip') as archive:
        return archive.read(f'ejj-context-discovery/{name}').decode()


def lookup(roots, kind, args):
    directory = base / 'repos'
    lines = []
    if kind == 'r':
        path, first, last = args
        target = (directory / path).resolve()
        if '.git' in target.parts or not any(target.is_relative_to((directory / r).resolve()) for r in roots):
            raise ValueError('Outside scope')
        first, last = int(first), int(last)
        if first < 1 or last < first:
            raise ValueError('Invalid range')
        lines = [(path, i, s) for i, s in enumerate(target.read_text().splitlines(), 1) if first <= i <= last]
    else:
        pattern = args[0]
        glob = args[1] if len(args) > 1 else '*'
        context = int(args[2]) if len(args) > 2 else 0
        if not 0 <= context <= 10 or len(args) > 3:
            raise ValueError('Invalid search parameters')
        cmd = ['rg', '--no-config', '--json', '--sort', 'path', '--hidden', '--no-ignore',
               '-g', glob, '-g', '!**/.git', '-i', '-C', str(context), '--', pattern, *roots]
        result = subprocess.run(cmd, cwd=directory, capture_output=True, timeout=8)
        if result.returncode > 1:
            raise ValueError(result.stderr.decode()[:140])
        for line in result.stdout.splitlines():
            event = json.loads(line)
            if event['type'] in ('match', 'context'):
                m = event['data']
                lines.append((m['path']['text'], m['line_number'], m['lines']['text'].rstrip('\r\n')))
    text, visible = [], {}
    for path, num, value in lines:
        if len(text) >= 64 or sum(map(len, text)) + len(value) > 5300:
            break
        text.append(f'{path}:{num}: {value}')
        visible.setdefault(path, []).append(num)
    body = '\n'.join(text) or '(no visible lines)'
    if len(text) < len(lines):
        body += f'\n[partial {len(text)}/{len(lines)} lines]'
    return body, visible


def main(arm, action, *args):
    assert re.fullmatch('[ABC][1-8]', arm)
    path = base / 'run' / (arm + '.jsonl')
    events = list(map(json.loads, path.read_text().splitlines())) if path.exists() else []
    last = 3 * int(arm[1])
    n = last - 2 + sum(e['action'] == 'end' for e in events)
    assert n <= last
    task = cases[str(n)]

    def emit(kind, body, **fields):
        event = dict(action=kind, ms=time.monotonic_ns() // 1_000_000, case=n, body=body, **fields)
        with path.open('a') as f:
            print(json.dumps(event, ensure_ascii=False), file=f)
        if kind != 'end':
            print(body)

    def show():
        case = cases[str(n)]
        scope = ', '.join(r + '@' + revs[r][:8] for r in case['roots'])
        emit('case', f"Case {n}. {case['prompt']}\nLookup cap {case['cap']}. Scope {scope}.")

    if not events and action == 'start':
        emit('start', '' if arm[0] == 'A' else package(arm, 'SKILL.md'))
    elif events and action == 'concept' and arm[0] in 'BC':
        emit(action, package(arm, 'references/concept.md'))
    elif events and action == 'go' and not any(e['action'] == 'case' for e in events):
        show()
    elif not any(e['action'] == 'case' and e['case'] == n for e in events):
        sys.exit('Use start then go')
    elif action == 'end':
        body = sys.stdin.read().strip()
        assert args in (('ok',), ('gap',)) and body
        emit(action, body, status=args[0])
        if n < last:
            n += 1
            show()
        else:
            print('Done')
    elif action in ('s', 'r'):
        used = 1 + sum(e['action'] in ('s', 'r') and e['case'] == n for e in events)
        prefix = f"{used}/{task['cap']}"
        try:
            if used > task['cap']:
                raise ValueError('Over cap')
            body, visible = lookup(task['roots'], action, args)
            emit(action, prefix + '\n' + body, args=args, visible=visible)
        except (ValueError, OSError, subprocess.TimeoutExpired) as exc:
            emit(action, prefix + ' failed: ' + str(exc)[:180], args=args, visible={}, error=True)
    else:
        sys.exit('Unknown operation')


if __name__ == '__main__':
    main(*sys.argv[1:])
