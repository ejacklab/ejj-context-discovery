"""Run from the repository root with Python 3 and PyYAML."""
from pathlib import Path
import re
import yaml


def metadata(path):
    return yaml.safe_load(path.read_text().split('---\n')[1])


folder = Path('docs/independence')
files = sorted(folder.glob('*.md'))
plan = Path('docs/plans/evaluator-independence.md').read_text()
expected = re.findall(r'^- \[ \] \*\*(EI\d\.\d)\*\*', plan, re.M)
found = []
for path in files + [Path('docs/01-overview.md')]:
    text = path.read_text()
    meta = metadata(path)
    assert meta.keys() == metadata(Path('docs/01-overview.md')).keys()
    assert meta['format_version'] == 1
    assert text.count('\n# ') == 1
    if path.parent == folder and path.name[0].isdigit():
        assert meta['id'] == 'ejj.context-discovery.ei-' + path.name[:2]
        found.extend(re.findall(r'^## (EI\d\.\d)\b', text, re.M))
    refs = set()
    for link in re.findall(r'\]\(([^)]+)\)', text):
        if link.startswith(('https://','#')):
            continue
        target = path.parent / link.split('#')[0]
        assert target.is_file(), (path, target)
        if target.suffix == '.md' and target.read_text().startswith('---\n'):
            refs.add(metadata(target)['id'])
    assert refs == set(meta['references']), (path, refs, meta['references'])
assert len(expected) == 36 and found == expected, found
print('36 task sections, local file targets and EJJ references verified')
