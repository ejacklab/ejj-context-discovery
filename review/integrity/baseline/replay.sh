#!/bin/sh
set -eu
cd "$(dirname "$0")/../../.."
b=review/integrity/baseline
export EJJ_UPSTREAM="$(cd "${1:?Pass upstream checkout path}" && pwd)"
sha256sum --quiet -c "$b/inputs.sha256"
(cd "$EJJ_UPSTREAM" && sha256sum --quiet -c -) < "$b/upstream.sha256"
python3 -B "$b/sequence.py"
result=$(python3 -B "$b/check_review.py")
printf '%s\n' "$result"
printf '%s\n' "$result" | sed -n '/^Rejected 16/,$p' | diff -u "$b/expected.txt" -
