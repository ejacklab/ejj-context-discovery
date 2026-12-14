from copy import deepcopy
import unittest

from fixtures import fixture
from revisions import revision_diff


class RevisionTests(unittest.TestCase):
    def setUp(self):
        self.old = fixture("rev3")
        self.new = deepcopy(self.old)
        self.new["revision"] += 1
        self.new.pop("review")
        self.new.pop("graph")

    def changed(self):
        result = revision_diff(self.old, self.new)
        self.assertEqual(result["route"], "recheck-coverage")
        self.assertEqual(result["invalidate"], ["review", "graph"])
        return result

    def test_same_id(self):
        self.new["input"]["context"]["duty"] = "No signed sheet is due."
        result = self.changed()
        self.assertEqual(result["edited"], ["duty"])
        self.assertEqual(result["direct"]["nodes"], ["sheet"])
        self.assertEqual(result["direct"]["needs"], ["n3"])
        self.new["revision"] -= 1
        with self.assertRaises(ValueError):
            revision_diff(self.old, self.new)

    def test_additions(self):
        for text in ("West Hall only. No signed sheet is due.",
                     "For tonight’s show no signed sheet is due."):
            with self.subTest(text=text):
                case = deepcopy(self.new)
                case["input"]["context"]["notice"] = text
                case["catalog"].append({"id": "notice", "locator": "Manager notice"})
                result = revision_diff(self.old, case)
                self.assertEqual(result["added"], ["notice"])
                self.assertFalse(any(result["direct"].values()))
                self.assertIn("question", result["reassess"])

    def test_partial_correction(self):
        self.new["input"]["context"]["duty"] = "Give me a signed check sheet after doors open even if nothing changes."
        self.assertEqual(self.changed()["direct"]["checks"], [])

    def test_withdrawal(self):
        self.new["input"]["context"].pop("duty")
        self.new["catalog"] = [r for r in self.new["catalog"] if r["id"] != "duty"]
        self.new["needs"][-1].update(refs=[], status="open", note="Duty unknown.")
        self.assertEqual(self.changed()["removed"], ["duty"])

    def test_changed_grants_and_metadata(self):
        self.assertEqual(revision_diff(self.old, self.new)["route"], "unchanged-evidence")
        self.assertEqual(revision_diff(self.old, self.new, access_changed=True)["route"], "recheck-coverage")
        self.new["catalog"][-1]["version"] = "show-2"
        self.assertEqual(self.changed()["edited"], ["duty"])

    def test_new_assignment(self):
        self.new["input"]["request"] = "Prepare next week's show."
        self.assertEqual(revision_diff(self.old, self.new), {"route": "new-case"})
