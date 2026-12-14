"""Shape tests for synthetic records. No authority or truth checks here."""
import unittest

from fixtures import FILES, fixture
from shape import loads, validate


class ShapeTests(unittest.TestCase):
    def test_decoding(self):
        for text in ('{"input":{"a":1,"a":2}}', r'{"a":0,"\u0061":2}',
                     'NaN', 'Infinity', '-Infinity', '1e999', '{"a":1,}'):
            with self.subTest(text=text), self.assertRaises(ValueError):
                loads(text)
        self.assertEqual(loads('{"a":1}'), {"a": 1})

    def test_read_legacy_without_approval(self):
        for name, path in FILES.items():
            with self.subTest(name=name):
                old = loads(path.read_text())
                self.assertEqual(old["schemaVersion"], "0.1")
                with self.assertRaises(ValueError):
                    validate(old)
                case = fixture(name)
                self.assertEqual(case, dict(old, schemaVersion="0.2"))
                validate(case)

    def test_unreviewed_request_only(self):
        case = fixture("rev1")
        del case["review"]
        case["input"] = {"request": "The sign is dim."}
        case["catalog"] = case["catalog"][:1]
        case["lookups"] = []
        for row in case["needs"]:
            row.update(status="open", refs=[], note="Observation alone.")
        validate(case)
        self.assertNotIn("review", case)
        case["needs"].pop()
        with self.assertRaises(ValueError):
            validate(case)

    def test_coverage(self):
        case = fixture("rev2")
        validate(case)
        case["review"]["decision"] = "RELEASE"
        with self.assertRaises(ValueError):
            validate(case)

    def test_interpreted(self):
        case = fixture("rev3")
        del case["review"]
        validate(case)
        case["graph"]["nodes"][0]["extra"] = 1
        with self.assertRaises(ValueError):
            validate(case)

    def test_decision(self):
        for name, question in [("ask", None), ("rev3", "Why?")]:
            case = fixture(name)
            validate(case)
            case["graph"]["question"] = question
            with self.assertRaises(ValueError):
                validate(case)

    def test_invalid_values(self):
        for path, value in [
            (["schemaVersion"], "0.3"), (["input", "request"], " \t\ufeff"),
            (["input", "context"], {}), (["input", "metadata"], {}),
            (["needs", 0, "refs"], []), (["needs", 1, "priority"], "should"),
            (["needs", 0, "status"], None), (["review", "inspected"], []),
            (["lookups", 0, "result"], "absent"), (["graph", "nodes"], []),
        ]:
            case = fixture("rev3")
            obj = case
            for key in path[:-1]:
                obj = obj[key]
            obj[path[-1]] = value
            with self.subTest(path=path), self.assertRaises(ValueError):
                validate(case)

    def test_reserved(self):
        for key in ["request", "null", "", " x", "x\n"]:
            case = fixture("ask")
            case["input"]["context"][key] = "text"
            with self.subTest(key=key), self.assertRaises(ValueError):
                validate(case)


if __name__ == "__main__":
    unittest.main()
