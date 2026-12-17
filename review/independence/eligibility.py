"""Simulation over coordinator-held identities. A clean result allows review only."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Assignment:
    # Actor IDs below are stable assignment identities, after resolving aliases.
    reviewer: str | None
    # Ordered contributor snapshots are cumulative across the entire inquiry.
    versions: tuple[tuple[str, ...], ...]
    complete: bool = True
    coordinator: str = "controller"


def eligibility(a):
    if a.reviewer is None:
        return "unavailable"
    if not a.coordinator.strip() or not a.complete or not a.versions or not a.reviewer.strip():
        return "unknown"
    previous = set()
    for row in a.versions:
        if not row or any(not x.strip() for x in row) or not previous.issubset(row):
            return "unknown"
        previous.update(row)
    return "conflict" if a.reviewer in previous | {a.coordinator} else "eligible"


if __name__ == '__main__':
    import unittest

    class AssignmentTest(unittest.TestCase):
        def test_examples(self):
            first = ('collector',)
            graph = first + ('interpreter',)
            repair = graph + ('editor',)
            aliases = {'writer-2': 'collector'}
            examples = [
                ('separate', Assignment('R', (first,)), 'eligible'),
                ('renamed', Assignment(aliases['writer-2'], (first, graph)), 'conflict'),
                ('deleted', Assignment('R', (first, ('interpreter',))), 'unknown'),
                ('reviewer rewrote', Assignment('R', (first, graph, graph+('R',))), 'conflict'),
                ('producer repaired', Assignment('R', (first, graph, repair)), 'eligible'),
                ('incomplete', Assignment('R', (graph,), False), 'unknown'),
                ('coordinator', Assignment('controller', (graph,)), 'conflict'),
                ('absent', Assignment(None, (graph,)), 'unavailable')]
            for name, assignment, expected in examples:
                with self.subTest(name=name):
                    self.assertEqual(eligibility(assignment), expected)
                    print(name, expected)

    unittest.main()
