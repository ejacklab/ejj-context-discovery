#!/bin/sh
# Run from any path. Use a checkout pinned to the revision in fixtures.py.
set -eu
root=$(CDPATH='' cd "$(dirname "$0")/../.." && pwd)
cd "$root"
export EJJ_INTENT_ROOT="$(cd "${1:?Supply the upstream checkout path}" && pwd)"
export PYTHONDONTWRITEBYTECODE=1
d=review/integrity
python3 -c "import sys;sys.path.insert(0,'$d');import fixtures;fixtures.check_pin()"
sh "$d/baseline/replay.sh" "$EJJ_INTENT_ROOT"
python3 -m unittest discover -s "$d" -v
python3 "$d/compare.py"
