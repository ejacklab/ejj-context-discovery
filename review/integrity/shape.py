"""Strict JSON decoding and snapshot shape only. Neither confers approval."""
import json
import math
from pathlib import Path

from jsonschema import Draft202012Validator


def _unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key {key!r}")
        result[key] = value
    return result


def _finite(token):
    value = float(token)
    if not math.isfinite(value):
        raise ValueError("non-finite JSON number")
    return value


def loads(text):
    """Reject ambiguous keys before constructing objects at every level."""
    return json.loads(text, object_pairs_hook=_unique,
                      parse_float=_finite, parse_constant=_finite)


_path = Path(__file__).resolve().parents[2] / "docs/integrity/case.schema.json"
_schema = loads(_path.read_text(encoding="utf-8"))
Draft202012Validator.check_schema(_schema)
_validator = Draft202012Validator(_schema)


def validate(case):
    """Check an already decoded JSON value. Raise ValueError on shape errors."""
    error = next(_validator.iter_errors(case), None)
    if error:
        raise ValueError(f"{error.json_path}: {error.validator} failed")
