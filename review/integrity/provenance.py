"""Compare parsed cases against independently retained originals and fresh grants."""


def _records(case):
    data = case["input"]
    records = {"request": ("request", data["request"])}
    for group in ("context", "evidence"):
        for key, passage in data.get(group, {}).items():
            if key in records:
                raise ValueError("duplicate source")
            records[key] = (group, passage)
    catalog = {entry["id"]: entry for entry in case["catalog"]}
    if len(catalog) != len(case["catalog"]) or catalog.keys() != records.keys():
        raise ValueError("catalog mismatch")
    return {key: (record, catalog[key]) for key, record in records.items()}


def provenance_errors(case, boundary, current):
    """Require schema-checked inputs. Never infer access from candidate metadata."""
    if not isinstance(current, (set, frozenset)):
        return ["missing current grants"]
    try:
        if case["caseId"] != boundary["caseId"]:
            return ["case identity changed"]
        if case["allowedSources"] != boundary["allowedSources"]:
            return ["source boundary changed"]
        originals = _records(boundary)
        retained = _records(case)
    except (KeyError, TypeError, ValueError, AttributeError):
        return ["invalid source inventory"]
    errors = []
    for key, record in retained.items():
        if key not in originals or key not in current:
            errors.append(f"ineligible source: {key}")
        elif originals[key] != record:
            errors.append(f"original mismatch: {key}")
    return errors
