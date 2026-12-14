"""Local snapshot consistency. Bind the case to retained originals separately."""
import json
import subprocess
from graphlib import CycleError, TopologicalSorter

import fixtures
import shape


def _refs(field, values, namespace):
    for i, value in enumerate(values):
        if value not in namespace:
            raise ValueError(f"{field}[{i}]: unresolved ID {value!r}")


def _ids(field, rows):
    result = set()
    for i, row in enumerate(rows):
        if row['id'] in result:
            raise ValueError(f"{field}[{i}].id: duplicate ID")
        result.add(row['id'])
    return result


def validate(case):
    shape.validate(case)
    sources = {"request"}
    for group in ("context", "evidence"):
        for key in case["input"].get(group, {}):
            if key in sources:
                raise ValueError(f"input.{group}: duplicate source {key!r}")
            sources.add(key)
    catalog = case["catalog"]
    if _ids("catalog", catalog) != sources:
        raise ValueError("catalog.id: must match input source IDs exactly")
    corrections = TopologicalSorter()
    for i, row in enumerate(catalog):
        targets = row.get("corrects", [])
        _refs(f"catalog[{i}].corrects", targets, sources)
        corrections.add(row["id"], *targets)
    try:
        corrections.prepare()
    except CycleError as exc:
        raise ValueError(f"catalog.corrects: cycle {exc.args[1]}") from exc

    needs = _ids("needs", case["needs"])
    for i, row in enumerate(case["needs"]):
        _refs(f"needs[{i}].refs", row["refs"], sources)
    for i, row in enumerate(case["lookups"]):
        if row["need"] not in needs:
            raise ValueError(f"lookups[{i}].need: unresolved need")
    budget = case["budget"]
    if len(case["lookups"]) > budget["maxLookups"]:
        raise ValueError("lookups: exceeds budget.maxLookups")
    if budget["returnsUsed"] > budget["maxReturns"]:
        raise ValueError("budget.returnsUsed: exceeds maxReturns")
    if "review" in case:
        review = case["review"]
        if review["revision"] != case["revision"]:
            raise ValueError("review.revision: different candidate")
        if review["reviewer"] in case["producers"]:
            raise ValueError("review.reviewer: producer cannot review")
        _refs("review.inspected", review["inspected"], sources)
        _refs("review.affected", review["affected"], needs)
    if "graph" in case:
        _graph(case, sources)


def _graph(case, sources):
    graph = case["graph"]
    for group in ("nodes", "edges", "checks"):
        for i, row in enumerate(graph[group]):
            path = f"graph.{group}[{i}]"
            refs = row.get("refs")
            if not isinstance(refs, list) or not refs or not all(isinstance(r, str) for r in refs):
                raise ValueError(f"{path}.refs: expected source IDs")
            _refs(path + ".refs", refs, sources)
            if row.get("basis") == "inference" and not str(row.get("note") or "").strip():
                raise ValueError(f"{path}.note: inference needs support")
    fixtures.check_pin()
    packet = {"input": case["input"], "graph": graph}
    result = subprocess.run(
        ["node", fixtures.SKILL / "run.mjs"], input=json.dumps(packet),
        text=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, timeout=20)
    if result.returncode:
        raise ValueError("graph: " + result.stderr.strip())
