---
format_version: 1
id: ejj.context-discovery.si-07
kind: principle
category: architecture-and-design
severity: consider
checks: []
references:
  - ejj.context-discovery.si-06
  - ejj.context-discovery.operating-flow
---
# Which attempts count after interruption?

**Wave 7 · Simulation** · [Coverage receipt](06-continuity.md) · [Operating flow](../design/03-operating-flow.md) · [Ledger](../../review/integrity/operations.py) · [Checks](../../review/integrity/test_operations.py)

## SI7.1 · Decide within a phase

Coverage allows STOP, DISCOVER and FORWARD. Final audit allows STOP, DISCOVER, REVISE, ASK, LIMITED and RELEASE. Apply priority only within that set.

1. Without a reviewer, stop and record the case, phase, revision and reason in coordinator history. Leave review absent. With compromised evidence integrity, withhold approval until reconciled.
2. Correct a known omission first, even with a faulty graph. DISCOVER spends one return. A required new read needs a lookup too. STOP if either necessary allowance is unavailable.
3. For a specific unverified lead, DISCOVER when both allowances remain. Otherwise retain the coverage limit. Coverage can FORWARD a faithful partial brief.
4. At final audit REVISE a defective graph against adequate input or STOP if no return remains. With a faithful graph ASK for an essential user choice, otherwise use LIMITED for material uncertainty or RELEASE when supported. An execution detail alone does not limit intent.

## SI7.2 · Account for operations outside the candidate

One trusted coordinator serializes reservations across workers. Retain case ID and original limits plus unique attempt ID, candidate revision, operation kind, bounded assignment, ordered events and outcome. For reads preserve actor, need and target. Keep the worker identity and repair request for returns. Protect these records separately from candidate edits.

Reserve before dispatch. Only a provably unsent cancellation frees capacity. Record dispatch before handing off work. Charge one lookup per external attempt including failures and one return per corrective dispatch including rejected repairs. A repair needing a read uses two distinct attempts. Keep lookup rows in dispatch order even when responses arrive in reverse order.

After shape validation, call `Ledger.validate_checkpoint(case)` on the independently retained state through that checkpoint. Require exact case, original limits, total dispatched returns and full ordered lookup history including the prior prefix. Pending operations block reuse. Compare versions and approvals separately under Wave 6. The simulator trusts coordinator memory. Losing that history requires reconciliation before resume.

## SI7.3 · Recover without replaying a charge

Recheck access, originals, version and outstanding assignment identity before reuse. If dispatch may have occurred, keep the charge and mark interrupted. After reconciliation close an unverifiable result as lost. Report an unavailable read with a note. Reject late or duplicate results. A malformed draft receives no approval. Any fresh repair needs a new ID and remaining allowance.

The [666 progress helper](https://github.com/ejacklab/ejj-intent-recovery/blob/ae81143adcc08cc6c4d2c0593c2fe85ae66f7463/tools/progress.mjs) test starts two IDs, leaves one at `noResult`, records the other as `malformed`, rejects its duplicate and skips an unstarted third ID. Reuse these lifecycle facts with opaque IDs. The helper alone cannot establish case scope, reservations, authorized targets, dispatched costs or a recoverable response. It cannot establish that an unanswered search had zero matches.

## SI7.4 · Boundary observations

| Simulation | Result |
| --- | --- |
| One lookup, no returns, possible lead | FORWARD with open coverage, then LIMITED absent a required choice |
| No lookups, omitted retained rule still applicable | DISCOVER and reuse within scope, one return and zero reads |
| No lookups, known omission requiring external read | STOP |
| Missing evidence and graph defect | DISCOVER first |
| Missing reviewer or unrepaired false graph after exhaustion | STOP |
| Two reserved reads, one lost, one completed | Third reservation refused, both dispatches charged despite late replies |
| Signed-sheet revisions 1, 2, 3 | Lookup totals 2, 3, 3 and charged returns 0, 1, 1. Deleted, reversed or truncated history and rolled-back counters rejected. |

Replay from the repository root with `python3 -B -m unittest discover -s review/integrity -p test_operations.py`. These are controlled in-memory transitions with simulated dispatches, without persistent crash recovery or live worker execution.
