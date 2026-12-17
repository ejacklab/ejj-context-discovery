"""Recheck recorded evidence and package, never invoke a model. Run with Python 3."""
import json
import statistics
from collections import Counter
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile

here = Path(__file__).resolve().parent
root = here.parents[1]
skill = root / ".agents/skills/ejj-context-discovery"
# The active working skill can advance independently of these v0.1 traces.
with ZipFile(root / "dist/ejj-context-discovery-v0.1.zip") as archive:
    files = {name: archive.read(f"{skill.name}/{name}").decode()
             for name in ["SKILL.md", "references/concept.md"]}


def rows(path):
    return [json.loads(line) for line in path.read_text().splitlines()]


def verify_package():
    archive_path = root / "dist/ejj-context-discovery-v0.1.zip"
    assert sha256(archive_path.read_bytes()).hexdigest() == (
        "930709f2c9b3c017ce76525ac4275bf9aff0873379709048ed2d40f32a28a288"
    )
    with ZipFile(archive_path) as z:
        assert sorted(z.namelist()) == sorted(f"{skill.name}/{p}" for p in files)
        for name, text in files.items():
            assert z.read(f"{skill.name}/{name}") == text.encode()

    activation = here / "activation"
    meta = json.loads((activation / "registered.json").read_text())
    assert meta["enabled"] and meta["scope"] == "repo" and meta["name"] == skill.name
    assert "description: " + meta["description"] in files["SKILL.md"].split("---")[1]
    plain, explicit = rows(activation / "requests.jsonl")
    assert explicit["prompt"] == "$" + skill.name + " " + plain["prompt"]
    for request, loaded in [(plain, False), (explicit, True)]:
        assert request["observed"] == [dict(description=True, full_skill=loaded,
                                            body=loaded, concept=False)]
    for run in ("implicit", "explicit"):
        log = rows(activation / (run + ".jsonl"))
        assert [e["read"] for e in log] == [*files, "uploads.md", "upload.py"]
        for e in log:
            content = files[e["read"]] if e["read"] in files else e["text"]
            assert sha256(content.encode()).hexdigest() == e["sha256"]


def verify_block(run):
    events = rows(here / "runs" / (run + ".jsonl"))
    assert [e["ms"] for e in events] == sorted(e["ms"] for e in events)
    body = files["SKILL.md"]
    if run[0] == "A":
        body = ""
    elif run[0] == "B":
        body = "".join(s for s in body.splitlines(True) if not s.startswith("On activation,"))
    assert events[0]["action"] == "start" and events[0]["body"] == body
    i = 1
    if run[0] == "C":
        assert events[i]["action"] == "concept" and events[i]["body"] == files["references/concept.md"]
        i += 1
    totals = Counter(load_ms=events[i]["ms"] - events[0]["ms"])
    for e in events:
        kind = e["action"]
        field = "setup" if kind in ("start", "concept") else "output" if kind == "answer" else "input"
        totals[field] += len(e["body"].encode())
    for t in list(cases)[:5] if run[1] == "1" else list(cases)[5:]:
        start = events[i]
        assert start["action"] == "case" and start["case"] == t
        case = cases[t]
        assert json.loads(start["body"]) == {**case, "sources": list(case["sources"])}
        available = case["supplied"].copy()
        expected, required, useful, _ = key[t]
        reads = []
        i += 1
        while events[i]["action"] == "read":
            e = events[i]
            name = e["source"]
            assert e["case"] == t and name in case["sources"]
            assert len(reads) < case["limits"][0]
            # In this pool D17 and E9 are earlier decisions. K6 follows policy.md.
            depth = 2 if name in ("D17", "K6", "E9") else 1
            assert depth <= case["limits"][1]
            if depth == 2:
                assert any(name in text for text in available.values())
            reads.append(name)
            text = case["sources"][name]
            assert e["body"] == (text or "unavailable")
            if text is None:
                totals["failed"] += 1
            else:
                available[name] = text
            i += 1
        end = events[i]
        assert end["action"] == "answer" and end["case"] == t
        a = json.loads(end["body"])
        for name, quote in a["evidence"].items():
            assert quote.strip() and quote in available[name], (run, t, name)
        missing = set(required) - a["evidence"].keys()
        assert not missing and a["status"] == expected and a["note"].strip(), (run, t)
        assert set(useful) <= set(reads)
        extra = len(reads) - len(useful)
        totals.update(checks=1, cited=len(required), reads=len(reads), extra=extra)
        elapsed = end["ms"] - start["ms"]
        totals["case_ms"] += elapsed
        durations.append(elapsed)
        print(run, t, expected, len(required), len(reads), extra, elapsed)
        i += 1
    assert i == len(events)
    return totals


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable assertions")
    for line in (here / "frozen.sha256").read_text().splitlines():
        digest, path = line.split()
        assert sha256((root / path).read_bytes()).hexdigest() == digest
    cases, key = [json.loads((here / f"{s}.json").read_text()) for s in ("cases", "key")]
    assert len(cases) == 10 and cases.keys() == key.keys()
    verify_package()
    print("run case stop required_cited reads extra ms")
    for arm in "ABC":
        durations = []
        total = verify_block(arm + "1") + verify_block(arm + "2")
        total["median_ms"] = statistics.median(durations)
        print(arm, json.dumps(dict(total), sort_keys=True))
    print("Mechanical checks passed. Review semantic judgments separately.")
