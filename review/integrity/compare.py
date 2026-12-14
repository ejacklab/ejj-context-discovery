"""Compare isolated mutations. A mechanical pass is never an approval."""
from collections import Counter
import json

import continuity
import fixtures
import links
from operations import Ledger
import shape
from fixtures import HERE, fixture
from historical import historical_result
from mutations import controls, mutate
from provenance import provenance_errors


def candidate_result(case, base):
    """Return the first blocking layer. Inputs are deliberately synthetic."""
    try:
        shape.validate(case)
    except ValueError:
        return "shape"
    try:
        links.validate(case)
    except ValueError:
        return "links/helper"
    original = fixture(base)
    forward = fixture("rev2") if base == "rev3" else None
    source_set = forward or original
    current = {s["id"] for s in source_set["catalog"]}
    if provenance_errors(case, source_set, current):
        return "provenance"
    return continuity_result(case, original, forward)


def continuity_result(case, original, forward):
    # The fixture supplies a retained dispatch record, independent of this copy.
    # These are replays of the SAME checkpoint. A later checkpoint must supply
    # its own reconciled operation history. Live transition rules are tested separately.
    limits = original["budget"]
    ledger = Ledger(original["caseId"], limits["maxLookups"], limits["maxReturns"])
    for i, row in enumerate(original["lookups"]):
        if i == 2 and limits["returnsUsed"]:
            ledger.reserve("return1", "return", 1, {"reason": "DISCOVER"})
            ledger.transition("return1", "sent")
            ledger.transition("return1", "done")
        task = {k: v for k, v in row.items() if k != "result"}
        key = f"read{i}"
        ledger.reserve(key, "lookup", 1 if i < 2 else 2, task)
        ledger.transition(key, "sent")
        ledger.transition(key, "done", row["result"])
    try:
        ledger.validate_checkpoint(case)
    except ValueError:
        return "operations"
    if forward is not None:
        try:
            continuity.validate_release(case, forward, fixture("rev2")["input"],
                                        continuity.reference_receipt(), access_checked=True)
        except ValueError:
            return "continuity"
    # Other fixtures have no separately captured release receipt. Assess the
    # snapshot only. Do not infer a prior FORWARD for the Riverside example.
    return "pass"


def compare(spec):
    name = spec["base"]
    original = mutate(fixture(name, "0.1"), spec["changes"])
    candidate = mutate(fixture(name), spec["changes"])
    return {"id": spec["id"], "base": name, "old": historical_result(original),
            "candidate": candidate_result(candidate, name)}


def main():
    fixtures.check_pin()
    known = [compare(spec) for spec in controls()]
    assert Counter(r["old"] for r in known) == {
        "shape": 16, "consistency": 9, "helper": 1, "pass": 6}
    assert not [r for r in known if r["candidate"] == "pass"], known
    unchanged = [compare({"id": name, "base": name, "changes": []})
                 for name in fixtures.FILES]
    assert all(r["candidate"] == r["old"] == "pass" for r in unchanged)
    cases = shape.loads((HERE / "independent" / "cases.json").read_text())
    fresh = [compare(spec) for spec in cases]
    print(json.dumps(dict(known=known, unchanged=unchanged, fresh=fresh), indent=2))


if __name__ == "__main__":
    main()
