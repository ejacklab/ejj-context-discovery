"""Synthetic coverage receipts only. No attempted delivery or live access check."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "integrity"))
from continuity import fixture, reference_receipt, validate_release

# scenario, declared prior exposure, saved challenge, declared first disclosure,
# expected continuity result, independently stipulated first event (simulation)
TRACES = (
    ("inherited", "yes", 3, 0, False, 0),
    ("early attachment", "yes", 3, 1, False, 1),
    ("revealing update", "yes", 3, 2, False, 2),
    ("missing disclosure", "unknown", 3, None, False, None),
    ("tie", "unknown", 3, 3, False, 3),
    ("accidental read", "yes", 3, 2, False, 2),
    ("staged", "no", 3, 4, True, 4),
    ("unverified history", "unknown", 3, 4, False, 4),
    ("false declaration", "no", 3, 4, True, 1),
)


def check(prior, saved, visible):
    receipt = reference_receipt()
    receipt["coverage_review"].update(
        blind=True, prior_exposure=prior, challenge_order=saved,
        first_view_order=visible,
    )
    try:
        validate_release(fixture("rev3"), fixture("rev2"), fixture("rev2")["input"],
                         receipt, access_checked=True)
    except ValueError as exc:
        if str(exc) != "unproven blind first pass":
            raise
        return False
    return True


class Exposure(unittest.TestCase):
    def test_coverage_traces(self):
        for name, prior, saved, visible, expected, actual in TRACES:
            with self.subTest(name=name):
                matched = check(prior, saved, visible)
                self.assertEqual(matched, expected)
                supported = matched and actual == visible and saved < actual
                self.assertEqual(supported, name == "staged")
                print(f"{name}: continuity={matched}, corroborated={supported}")


if __name__ == "__main__":
    unittest.main()
