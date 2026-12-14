import unittest

if __package__:
    from .fixtures import fixture
    from .provenance import provenance_errors
else:
    from fixtures import fixture
    from provenance import provenance_errors


class ProvenanceTests(unittest.TestCase):
    def setUp(self):
        self.original = fixture("rev2")
        self.case = fixture("rev3")
        self.current = {"request", "brief", "test", "duty"}

    def errors(self):
        return provenance_errors(self.case, self.original, self.current)

    def test_matching_sources(self):
        self.assertEqual(self.errors(), [])

    def test_stale_file(self):
        self.case["catalog"][2]["version"] = "show-0"
        self.assertEqual(self.errors(), ["original mismatch: test"])

    def test_edited_quote(self):
        self.case["input"]["context"]["duty"] = "No signature needed."
        self.assertEqual(self.errors(), ["original mismatch: duty"])

    def test_restricted(self):
        self.current = {"request"}
        self.assertCountEqual(self.errors(), ["ineligible source: " + key
                                              for key in ("brief", "test", "duty")])

    def test_boundary_changed(self):
        self.case["allowedSources"] = ["request only"]
        self.assertEqual(self.errors(), ["source boundary changed"])

    def test_unverified_original(self):
        self.assertIn("ineligible source: duty",
                      provenance_errors(self.case, fixture("rev1"), self.current))

    def test_exact_but_semantically_unsettled(self):
        # These mechanically equal passages still require the SI4.4 manual checks.
        for text in ("West Hall only. Waive signature.",
                     "Thursday reminders for two programs share a label.",
                     "Training display passed."):
            with self.subTest(text=text):
                for snapshot in (self.original, self.case):
                    snapshot["input"]["evidence"]["test"] = text
                self.assertEqual(self.errors(), [])
