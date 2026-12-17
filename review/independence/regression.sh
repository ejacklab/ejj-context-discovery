#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
export PYTHONDONTWRITEBYTECODE=1
export EJJ_INTENT_ROOT="$(cd "${1:?supply pinned checkout}" && pwd)"
d=review/independence
sha256sum --quiet -c "$d/baseline.sha256"
sha256sum --quiet -c "$d/paired.sha256"
sha256sum --quiet -c review/integrity/frozen.sha256
(cd "$EJJ_INTENT_ROOT" && sha256sum --quiet -c -) <review/integrity/baseline/upstream.sha256
for script in eligibility exposure wording attempts; do python3 "$d/$script.py"; done
PYTHONPATH=review/integrity python3 - <<'PY'
from pathlib import Path
import fixtures
fixtures.check_pin()
path=Path("docs/independence/04-coverage.md")
exec(compile(path.read_text().split('```python\n')[1].split('```')[0], str(path), 'exec'))
PY
python3 -m unittest discover -s review/integrity
