from copy import deepcopy
import unittest
from continuity import validate_release, reference_receipt
from fixtures import fixture


class ContinuityTests(unittest.TestCase):
    def setUp(self):
        self.case = fixture("rev3")
        self.before = fixture("rev2")
        self.sent = deepcopy(self.before["input"])
        self.record = reference_receipt()

    def check(self):
        validate_release(self.case, self.before, self.sent, self.record, access_checked=True)

    def rejected(self):
        with self.assertRaises(ValueError):
            self.check()

    def test_operational_append(self):
        self.check()
        self.case["lookups"].append(dict(actor="collector", need="n1",
                                         target="Usher clarification", result="no_match"))
        self.check()

    def test_access_missing(self):
        with self.assertRaises(ValueError):
            validate_release(self.case, self.before, self.sent, self.record)

    def test_predecessor_required(self):
        self.before = None
        self.rejected()

    def test_no_receipt(self):
        self.record = None
        self.rejected()

    def test_transfer(self):
        self.case["caseId"] = "other"
        self.rejected()

    def test_duty_edit(self):
        self.case["input"]["context"]["duty"] = "Cancelled."
        self.rejected()

    def test_changed_dispatch(self):
        self.sent["context"]["duty"] += " "
        self.rejected()

    def test_graph_edit(self):
        self.case["graph"]["nodes"][-1]["text"] = "No sheet."
        self.rejected()

    def test_changed_decision(self):
        self.case["review"]["decision"] = "LIMITED"
        self.rejected()

    def test_changed_need_even_with_new_final_review(self):
        for row in [self.case, self.record["final"]]:
            row["needs"][2]["note"] = "Different duty"
        self.rejected()

    def test_missing_revision(self):
        for row in [self.case, self.record["final"]]:
            row["revision"] = row["review"]["revision"] = 4
        self.rejected()

    def test_request_only(self):
        for row in [self.case, self.record["final"]]:
            row["review"]["inspected"] = ["request"]
        self.record["final_review"]["inspected"] = ["request"]
        self.rejected()

    def test_self_review(self):
        for row in [self.case, self.record["final"]]:
            row["review"]["reviewer"] = "collector"
        self.record["final_review"]["reviewer"] = "collector"
        self.rejected()

    def test_removed_original_producer(self):
        for row in [self.case, self.record["final"], self.record["final_review"]]:
            row["producers"] = ["interpreter"]
        self.rejected()

    def test_blind_order(self):
        record = self.record["coverage_review"]
        record.update(blind=True)
        self.rejected()
        record.update(prior_exposure="no", challenge_order=2, first_view_order=1)
        self.rejected()
        record.update(first_view_order=3)
        self.check()
        record.update(prior_exposure="yes")
        self.rejected()

    def test_graph_repair(self):
        prior = deepcopy(self.case)
        prior["graph"]["nodes"][-1]["text"] = "Provide a check sheet."
        prior["review"].update(decision="REVISE", affected=["n3"],
                               next="Restore signature and deadline.",
                               reason="Missing signature and deadline.")
        self.record["repairs"].append(dict(snapshot=prior, handoff=deepcopy(self.sent),
                                          review=deepcopy(self.record["final_review"])))
        self.case["revision"] = self.case["review"]["revision"] = 4
        self.case["budget"]["returnsUsed"] = 2
        self.rejected()
        self.record["final"] = {k: deepcopy(v) for k, v in self.case.items()
                                if k not in ("lookups", "budget")}
        self.check()
        prior["catalog"][-1]["version"] = "different"
        self.rejected()
