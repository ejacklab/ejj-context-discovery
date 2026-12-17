"""Build the release with --build, or verify it without changing files."""
import argparse
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

root = Path(__file__).resolve().parents[2]
name = 'ejj-context-discovery'
target = root / 'dist' / f'{name}-v0.3.zip'
files = {f'{name}/{path}': (root / '.agents/skills' / name / path).read_bytes()
         for path in ('SKILL.md', 'references/concept.md')}

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--build', action='store_true')
if parser.parse_args().build:
    with ZipFile(target, 'w') as archive:
        for path, body in files.items():
            info = ZipInfo(path)
            info.external_attr = 0o100644 << 16
            archive.writestr(info, body, compress_type=ZIP_DEFLATED)
with ZipFile(target) as archive:
    if archive.namelist() != list(files) or any(archive.read(f) != body for f, body in files.items()):
        raise SystemExit('Unexpected files or content')
skill = files[f'{name}/SKILL.md'].decode()
if not (skill.startswith(f'---\nname: {name}\ndescription: ') and
        '\n---\n\n# EJJ Context Discovery v0.3\n' in skill and
        '(references/concept.md)' in skill and files[f'{name}/references/concept.md'].strip()):
    raise SystemExit('Check skill metadata, version and reference')
print('Verified', target.name)
