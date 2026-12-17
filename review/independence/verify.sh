#!/bin/sh
# Replay mechanical controls and recheck recorded evidence. Semantic judgments are retained observations.
set -eu
cd "$(dirname "$0")/../.."
export PYTHONDONTWRITEBYTECODE=1
d=review/independence
upstream="$(cd "${1:?supply pinned upstream checkout}" && pwd)"
sha256sum --quiet -c "$d/frozen.sha256" "$d/protocol.sha256"
python3 "$d/verify_docs.py"
python3 "$d/timeline.py" | diff - "$d/progress.md"
sh "$d/regression.sh" "$upstream"
cd "$d/trial"
sha256sum --quiet -c ../reserved.sha256 before-grading.sha256 grades.sha256 disclosure.sha256 forward.sha256 repeat.sha256
# Two records were moved to early/ after a comparison found an obsolete graph.
sed -E 's/  (zv2|post2)\.json$/  early\/\1.json/' early-manifest.sha256 | sha256sum --quiet -c -
python3 check_graphs.py "$upstream" all v0 v1 v2 v3 | diff - structure.txt
python3 summarize.py | diff - summary.txt
echo 'Verified stored evidence, task order, graph structure, mappings and recorded counts.'
