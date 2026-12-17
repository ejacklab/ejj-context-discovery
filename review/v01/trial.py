"""Offline test fixture only. From a scratch directory, run trial.py A1 start, etc."""
import json
from pathlib import Path
import sys
import time
from zipfile import ZipFile

here = Path(__file__).resolve().parent


def original(name):
    with ZipFile(here.parents[1] / "dist/ejj-context-discovery-v0.1.zip") as archive:
        return archive.read(f"ejj-context-discovery/{name}").decode()


cases = json.loads((here / "cases.json").read_text())
run, op, *args = sys.argv[1:]
if run not in {"A1", "A2", "B1", "B2", "C1", "C2"}:
    sys.exit("Unknown run")
block = list(cases)[:5] if run[1] == "1" else list(cases)[5:]
path = Path(run + ".jsonl")
events = [json.loads(line) for line in path.read_text().splitlines()] if path.exists() else []


def emit(action, data, **fields):
    body = data if isinstance(data, str) else json.dumps(data, ensure_ascii=False)
    row = dict(ms=time.monotonic_ns() // 1_000_000, action=action, **fields, body=body)
    with path.open("a") as fp:
        print(json.dumps(row, ensure_ascii=False), file=fp)
    if action != "answer":
        print(body)


def show(i):
    t = block[i]
    case = cases[t]
    emit("case", {**case, "sources": list(case["sources"])}, case=t)


index = sum(e["action"] == "answer" for e in events)
if op == "start" and not events:
    text = ""
    if run[0] != "A":
        text = original("SKILL.md")
        if run[0] == "B":
            text = "".join(line for line in text.splitlines(True) if not line.startswith("On activation,"))
    emit("start", text)
elif not events or index == len(block):
    sys.exit("Not started or already finished")
elif op == "concept" and run[0] == "C":
    emit("concept", original("references/concept.md"))
elif op == "next" and not any(e["action"] == "case" for e in events):
    show(0)
else:
    t = block[index]
    if not args or args[0] != t or not any(e["action"] == "case" and e["case"] == t for e in events):
        sys.exit("Use current case ID")
    if op == "read" and len(args) == 2:
        key = args[1]
        attempts = sum(e["action"] == "read" and e["case"] == t for e in events)
        if attempts >= cases[t]["limits"][0] or key not in cases[t]["sources"]:
            result = "out of scope or over limit"
        else:
            result = cases[t]["sources"][key] or "unavailable"
        emit("read", result, case=t, source=key)
    elif op == "submit":
        answer = json.load(sys.stdin)
        if set(answer) != {"status", "evidence", "note"} or not isinstance(answer["evidence"], dict):
            sys.exit("Use status, evidence object and note")
        emit("answer", answer, case=t)
        if index + 1 < len(block):
            show(index + 1)
        else:
            print("Done")
    else:
        sys.exit("Unknown operation")
