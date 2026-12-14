import unittest
from copy import deepcopy

import links
from fixtures import FILES, fixture
from mutations import controls, mutate
from provenance import provenance_errors


class Links(unittest.TestCase):
    def test_examples(self):
        for name in FILES:
            with self.subTest(name=name):
                links.validate(fixture(name))

    def test_original_six(self):
        rows = [x for x in controls() if x["id"].startswith("other-")]
        self.assertEqual(len(rows), 6)
        for row in rows:
            with self.subTest(id=row["id"]), self.assertRaises(ValueError):
                links.validate(mutate(fixture(row["base"]), row["changes"]))

    def test_namespaces(self):
        for path, value in [
            (["input","evidence","brief"], "duplicate"),
            (["catalog",1,"id"], "test"),
            (["needs",1,"id"], "n1"),
            (["needs",1,"refs"], ["n1"]),
            (["lookups",0,"need"], "brief"),
            (["review","inspected"], ["request","n1"]),
            (["review","affected"], ["brief"]),
            (["budget","returnsUsed"], 3),
            (["graph","nodes",0,"id"], "read"),
            (["graph","edges",0,"to"], "brief"),
            (["graph","checks",0,"refs"], ["ready"]),
            (["graph","edges",0,"refs"], ["n1"]),
            (["graph","nodes",0,"refs"], ["other"]),
        ]:
            with self.subTest(path=path), self.assertRaisesRegex(ValueError, path[0]):
                links.validate(mutate(fixture("rev3"), [dict(path=path,value=value)]))

    def test_corrections(self):
        for target in ["brief", "test", "unknown"]:
            case = fixture("rev3")
            case["catalog"][1].update(corrects=[target], scope="show")
            case["catalog"][2].update(corrects=["brief"], scope="show")
            with self.subTest(target=target), self.assertRaisesRegex(ValueError, "corrects"):
                links.validate(case)

    def test_inference_and_direct_check(self):
        for field in ["nodes","edges","checks"]:
            case = fixture("rev3")
            next(x for x in case["graph"][field] if x.get("basis")=="inference").pop("note")
            with self.subTest(field=field), self.assertRaisesRegex(ValueError, "required|note"):
                links.validate(case)
        case = fixture("rev3")
        case["graph"]["checks"].clear()
        with self.assertRaisesRegex(ValueError, "missing checks"):
            links.validate(case)

    def test_shared_paths(self):
        case = fixture("rev3")
        g = case["graph"]
        g["nodes"].append(dict(id="view",roles=["means"],text="Provide a visible sign.",refs=["brief"]))
        g["edges"].extend([dict(g["edges"][0],to="view"),dict(g["edges"][0], **{"from":"view"})])
        g["checks"].append(dict(g["checks"][0], **{"from":"view"}))
        links.validate(case)
        g["edges"].pop(0)
        links.validate(case)
        g["checks"].pop(0)
        with self.assertRaisesRegex(ValueError, "prepare:read"):
            links.validate(case)

    def test_same_words_distinct_cases(self):
        original = fixture("rev2")
        foreign = deepcopy(original)
        foreign["caseId"] = "other"
        links.validate(foreign)
        ids = {row["id"] for row in original["catalog"]}
        self.assertEqual(provenance_errors(foreign, original, ids), ["case identity changed"])
