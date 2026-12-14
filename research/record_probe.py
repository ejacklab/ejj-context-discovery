"""Exploratory retrieval on the supplied-brief study. Pass independent.json as argv[1]."""
import json
import re
import sqlite3
import sys
from pathlib import Path

# Manually selected records of interest. Only used for reporting after retrieval.
targets = ["deskRule"] * 5 + ["handover", "monday", "bench"]
stop = set("a an the this that you can please put on in of for to and is both each out".split())


def terms(text):
    return set(re.findall("[a-z0-9]{2,}", text.lower())) - stop


def probe(name, case):
    db = sqlite3.connect(":memory:")
    db.execute("CREATE VIRTUAL TABLE records USING fts5(id UNINDEXED, body, tokenize='porter unicode61')")
    db.executemany("INSERT INTO records VALUES (?,?)", case["context"].items())

    def search(tokens):
        if not tokens:
            return []
        query = " OR ".join(sorted(tokens))
        rows = db.execute("SELECT id FROM records WHERE records MATCH ? ORDER BY rank,id", (query,))
        return [row[0] for row in rows]

    seed = terms(case["request"])
    first = search(seed)[:3]
    expanded = set()
    for key in first:
        expanded.update(terms(case["context"][key]))
    extra = [key for key in search(expanded - seed) if key not in first][:2]
    direct = search(seed)[:5]
    # Post-hoc control for the Alder Court examples. Expand only from a matching notice.
    scoped = search(set("alder court thursday reminder run".split()))[:3] if name in {"T1","T2","T3","T4","T5"} else []
    if any("coordinator" in case["context"][key].lower() for key in scoped):
        scoped += [key for key in search({"coordinator"}) if key not in scoped][:2]
    db.close()
    return first, extra, direct, scoped


print("case | first three | added | target | direct hit | expanded hit | scoped results")
for (name, case, *_), target in zip(json.loads(Path(sys.argv[1]).read_text()), targets, strict=True):
    first, extra, direct, scoped = probe(name, case)
    print(name, first, extra, target, target in direct, target in first + extra, scoped)
