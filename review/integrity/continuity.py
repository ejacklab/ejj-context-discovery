"""Compare trusted coordinator records to a proposed result. No receipt issuance."""
from copy import deepcopy
from fixtures import fixture
from shape import validate

COVERED = ("schemaVersion", "caseId", "allowedSources", "input", "catalog", "needs")


def _require(condition, message):
    if not condition:
        raise ValueError(message)


def _snapshot(case):
    return {k: v for k, v in case.items() if k not in ("lookups", "budget")}


def validate_release(case, forward, handoff, receipt, *, access_checked=False):
    """Check continuity only, after trusted access, shape, link and history checks."""
    _require(access_checked is True, "recheck current source access")
    try:
        validate(forward)
        validate(case)
        _require(forward["review"]["decision"] == "FORWARD", "no FORWARD")
        _require(case["review"]["decision"] in ("RELEASE", "LIMITED", "ASK"),
                 "not a delivery decision")
        _require(_snapshot(forward) == receipt["coverage"], "coverage receipt mismatch")
        _require(handoff == receipt["handoff"] == forward["input"], "handoff mismatch")
        _require(_snapshot(case) == receipt["final"], "final receipt mismatch")
        _check_review(forward, receipt["coverage_review"])
        previous = forward
        _require(isinstance(receipt["repairs"], list), "missing repair history")
        for repair in receipt["repairs"]:
            prior = repair["snapshot"]
            validate(prior)
            _require(prior["review"]["decision"] == "REVISE", "invalid repair")
            _require(repair["handoff"] == handoff, "changed repair input")
            _check_step(previous, prior)
            _check_review(prior, repair["review"])
            previous = prior
        _check_step(previous, case)
        _check_review(case, receipt["final_review"])
    except (KeyError, TypeError, AttributeError) as exc:
        raise ValueError("missing or malformed predecessor or receipt") from exc


def _check_step(previous, case):
    _require(case["revision"] == previous["revision"] + 1, "missing predecessor")
    _require(all(case[k] == previous[k] for k in COVERED), "renew coverage")
    _require(set(previous["producers"]) <= set(case["producers"]), "lost producer")


def _check_review(case, evidence):
    review = case["review"]
    _require(review["revision"] == case["revision"], "stale review")
    _require(evidence["reviewer"] == review["reviewer"] and
             evidence["producers"] == case["producers"] and
             review["reviewer"] not in case["producers"], "assignment mismatch")
    inspected = set(review["inspected"])
    _require(inspected == set(evidence["inspected"]), "inspection record mismatch")
    required = {"request", *evidence["decisive"]}
    for need in case["needs"]:
        if need["priority"] == "must":
            required.update(need["refs"])
    if "graph" in case:
        for kind in ("nodes", "edges", "checks"):
            for item in case["graph"][kind]:
                required.update(item["refs"])
    _require(required <= inspected, "material source not inspected")
    _require(evidence["challenge"] == review["challenge"], "missing omission check")
    _require(evidence["prior_exposure"] in ("yes", "no", "unknown"), "exposure unknown")
    _require(type(evidence["blind"]) is bool, "invalid blind claim")
    if evidence["blind"]:
        challenge, exposure = evidence["challenge_order"], evidence["first_view_order"]
        _require(evidence["prior_exposure"] == "no" and type(challenge) is int
                 and type(exposure) is int and 0 <= challenge < exposure,
                 "unproven blind first pass")


def reference_receipt():
    """Synthetic signed-sheet evidence only. Never derive receipts from live candidates."""
    brief, result = fixture("rev2"), fixture("rev3")

    def assignment(case):
        return dict(reviewer="reviewer", producers=case["producers"],
                    inspected=["request", "brief", "test", "duty"],
                    decisive=["brief", "test", "duty"],
                    challenge=case["review"]["challenge"],
                    prior_exposure="unknown", blind=False)

    return deepcopy(dict(coverage=_snapshot(brief), final=_snapshot(result),
                         handoff=deepcopy(brief["input"]), repairs=[],
                         coverage_review=assignment(brief), final_review=assignment(result)))
