"""Conservative evidence invalidation for validated, permitted snapshots."""
from provenance import _records


def revision_diff(before, after, *, access_changed=False):
    """Route evidence changes only. Never return a verdict or source text."""
    if (before["caseId"] != after["caseId"] or
            before["input"]["request"] != after["input"]["request"]):
        return {"route": "new-case"}
    old, new = _records(before), _records(after)
    added = new.keys() - old.keys()
    removed = old.keys() - new.keys()
    edited = {k for k in old.keys() & new.keys() if old[k] != new[k]}
    boundary = access_changed or before["allowedSources"] != after["allowedSources"]
    if not (added or removed or edited or boundary or before["catalog"] != after["catalog"]):
        return {"route": "unchanged-evidence"}
    if after["revision"] <= before["revision"]:
        raise ValueError("advance evidence revision")
    graph = before.get("graph", {})
    touched = removed | edited

    def hits(rows):
        return [row.get("id", i) for i, row in enumerate(rows)
                if touched.intersection(row["refs"])]

    direct = {"needs": hits(before["needs"])}
    for group in ("nodes", "edges", "checks"):
        direct[group] = hits(graph.get(group, []))
    return {"route": "recheck-coverage", "added": sorted(added),
            "removed": sorted(removed), "edited": sorted(edited),
            "direct": direct, "invalidate": ["review", "graph"],
            "reassess": ["needs", "priorities", "nodes", "edges", "checks", "question"]}
