"""Coordinator simulation of reviewer dispatch. It never issues a release."""
import unittest
from eligibility import Assignment, eligibility


class ReviewHistory:
    def __init__(self):
        self.events = []
        self.sent = {}
        self.active = None

    def send(self, key, assignment, revision):
        if key in self.sent or self.active is not None:
            raise ValueError('duplicate or unresolved attempt')
        if eligibility(assignment) != 'eligible':
            self.events.append((key, 'coordinator stop'))
            return False
        self.active = key
        self.sent[key] = (assignment.reviewer, revision)
        self.events.append((key, 'sent'))
        return True

    def close(self, key, actor, revision, outcome):
        if key != self.active or self.sent.get(key) != (actor, revision):
            raise ValueError('late, duplicate, wrong actor or stale')
        if outcome not in ('interrupted', 'timed out', 'received', 'access lost'):
            raise ValueError('unrecognized outcome')
        self.events.append((key, outcome))
        self.active = None


class Recovery(unittest.TestCase):
    def test_missing(self):
        h = ReviewHistory()
        self.assertFalse(h.send('a', Assignment(None, (('D',),)), 1))
        self.assertEqual(h.events, [('a','coordinator stop')])
        self.assertFalse(h.sent)

    def test_replace(self):
        for reason in ('interrupted', 'timed out', 'access lost'):
            with self.subTest(reason=reason):
                h = ReviewHistory()
                a, b = [Assignment(name, (('D',),)) for name in ('E','F')]
                h.send('a', a, 1)
                h.events.append(('a', 'candidate visible'))
                self.assertRaises(ValueError, h.send, 'b', b, 1)
                h.close('a', 'E', 1, reason)
                self.assertRaises(ValueError, h.close, 'a', 'E', 1, 'received')
                if reason == 'access lost':
                    self.assertEqual(len(h.sent), 1)
                    continue  # wait for separate access and coverage decisions
                h.send('b', b, 1)
                for bad in [('a','E',1), ('b','E',1), ('b','F',2)]:
                    self.assertRaises(ValueError, h.close, *bad, 'received')
                h.close('b','F',1,'received')
                self.assertRaises(ValueError, h.close, 'b','F',1,'received')
                self.assertEqual(len(h.sent), 2)
                self.assertIn(('a','candidate visible'), h.events)
                self.assertEqual(sum(ev=='received' for _,ev in h.events), 1)


if __name__ == '__main__':
    unittest.main()
