"""Replay explicit readings. Semantic judgments are documented, not automated."""
from copy import deepcopy
import json
import subprocess
import unittest

from fixtures import SKILL, check_pin, fixture


def packet(case):
    return {key: deepcopy(case[key]) for key in ("input", "graph")}


class Compatibility(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        check_pin()

    def helper(self, data, *flags, reject=False):
        result = subprocess.run(["node", SKILL / "run.mjs", *flags],
                                input=json.dumps(data), text=True,
                                capture_output=True, timeout=20)
        self.assertEqual(result.returncode, 1 if reject else 0, result.stderr)
        return result.stderr if reject else json.loads(result.stdout)

    def test_projection(self):
        original = fixture("rev3")
        data = packet(original)
        self.assertEqual(data["input"], fixture("rev2")["input"])
        self.assertEqual(set(data["input"]), {"request", "context", "evidence"})
        self.assertIn("unexpected packet field", self.helper(original, reject=True))
        self.assertIn("missing checks", self.helper(
            dict(data, graph=dict(data["graph"], checks=[])), reject=True))

    def test_positive_readings(self):
        for name, states, gaps, status in [
            ("rev3", ["ready"], [], "RESOLVED"),
            ("ask", ["runs", "live"], ["coverage", "why"], "PARTIAL")
        ]:
            data = packet(fixture(name))
            result = self.helper(data)
            self.assertEqual(result["graph"], data["graph"])
            self.assertEqual(result["review"]["conditions"], states)
            self.assertEqual(result["review"]["intentGaps"], gaps)
            summary = self.helper(data, "--v01")
            self.assertEqual(summary, result["summary"])
            self.assertEqual(summary["disambiguation"]["status"], status)
            if name == "rev3":
                self.assertIn("signed check sheet before doors open", summary["intent"]["WHAT"])
                self.assertIn("No adjustment is indicated", summary["intent"]["WHAT"])
            else:
                self.assertEqual(summary["disambiguation"]["question"], data["graph"]["question"])

    def test_revision(self):
        data = packet(fixture("rev3"))
        changed = deepcopy(data["input"])
        changed["context"]["duty"] = "No signed sheet is required tonight."
        draft = self.helper(dict(data, next=changed), "--revise")
        self.assertEqual(draft["stale"], ["duty"])
        self.assertNotIn("sheet", [n["id"] for n in draft["draft"]["nodes"]])
        withdrawn = deepcopy(data["input"])
        del withdrawn["evidence"]
        revised = self.helper(dict(data, next=withdrawn, withdrawn=["test"]), "--revise")
        self.assertEqual(revised["stale"], ["test"])
        self.assertNotIn("ready", [n["id"] for n in revised["draft"]["nodes"]])
        self.assertEqual(revised["draft"]["checks"], [])
        self.assertIn("unknown withdrawn source", self.helper(
            dict(data, next=withdrawn, withdrawn=["missing"]), "--revise", reject=True))

    def test_semantically_wrong_but_structurally_valid(self):
        reversed_duty = packet(fixture("rev3"))
        reversed_duty["input"]["context"]["duty"] = "No signed sheet is required tonight."

        dated = fixture("rev3")
        dated["input"]["evidence"]["test"] = "The usher confirmed balcony readability."
        next(x for x in dated["catalog"] if x["id"] == "test")["effective"] = "Tonight only"
        undated = packet(dated)
        next(x for x in dated["catalog"] if x["id"] == "test")["effective"] = "Yesterday only"
        self.assertEqual(packet(dated), undated)

        motive = packet(fixture("rev3"))
        reason = next(n for n in motive["graph"]["nodes"] if n["id"] == "reason")
        reason["text"] = "The manager wants to avoid an insurance penalty."

        joint = packet(fixture("ask"))
        joint["input"]["context"]["assignment"] = (
            "Desk manager for this Friday: Skip both the library and pool reminders for Riverside."
        )
        for label, data in [("waiver", reversed_duty), ("date", undated),
                            ("motive", motive), ("joint", joint)]:
            with self.subTest(label=label):
                self.assertEqual(self.helper(data)["graph"], data["graph"])
