"""Compare exact approved wording with proposed wording. A mismatch requires review."""
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[2]


def unchanged(reviewed, outgoing):
    return isinstance(reviewed, str) and bool(reviewed.strip()) and reviewed == outgoing


class Wording(unittest.TestCase):
    def test_ask(self):
        original = json.loads((ROOT/'docs/design/examples/03-open-scope.json').read_text())
        q = original['graph']['question']
        probes = json.loads((ROOT/'review/integrity/independent/cases.json').read_text())
        changed = next(row for row in probes if row['id'] == 'H07')['changes'][0]['value']
        self.assertTrue(unchanged(q, q))
        self.assertFalse(unchanged(q, changed))
        self.assertFalse(unchanged(None, changed))
        # Even a neutral paraphrase needs a new check. No semantic conclusion here.
        self.assertFalse(unchanged(q, 'Which Friday runs should be excluded?'))

    def test_duty(self):
        s = 'No adjustment indicated. Provide a signed check sheet before doors open.'
        self.assertTrue(unchanged(s, s))
        self.assertFalse(unchanged(s, s.split('.')[0]+'.'))
        self.assertFalse(unchanged(s, s.replace('before','after')))
        self.assertFalse(unchanged('', ''))


if __name__ == '__main__':
    unittest.main()
