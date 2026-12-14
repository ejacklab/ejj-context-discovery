---
format_version: 1
id: ejj.context-discovery.si-06
kind: principle
category: architecture-and-design
severity: consider
checks: []
references:
  - ejj.context-discovery.si-01
  - ejj.context-discovery.si-02
---
# When can a review still be used?

[Baseline sequence](01-baseline.md) · [Snapshot fields](02-shape.md) · Wave 6

## SI6.1 · Keep the reviewed brief

The coordinator retains the independently evaluated FORWARD snapshot before dispatch. Preserve schema version, case ID, revision, allowed sources, original producers, exact input, ordered catalog, complete needs and the coverage decision including reviewer, challenge and inspected IDs. Compare decoded objects directly. Preserve array order and exact string values including whitespace. Object member order carries no meaning. Use the strict decoder before comparison.

The receipt belongs to the coordinator, outside the candidate writer's control. It is a trusted input for this comparison. If it is lost, untrusted or no longer permissible to retain, withhold reuse and obtain fresh review within the permitted scope. Do not reconstruct approval from a candidate. Check current access and original versions independently before reuse. Changes to needs, passages, attribution or boundaries require new coverage even when source IDs remain identical.

Budget and lookup records follow separate history checks. A harmless appended read alone leaves coverage intact. New material evidence from that read must enter a new review.

## SI6.2 · Match the actual dispatch and result

Capture the actual interpreter input at dispatch and compare it with the retained handoff, approved input and final case input. Archive the final evidence snapshot including graph and decision at review time. The same case must advance one revision per step. Retain each intermediate graph REVISE snapshot, its handoff and independent review in order. A graph-only repair can reuse unchanged coverage. It requires a fresh result review. A changed graph cannot inherit the previous verdict.

The [continuity check](../../review/integrity/continuity.py) compares a trusted receipt to separate candidate, predecessor and dispatch records. Its success means only that they agree. Source eligibility, operation history, assignment authenticity, graph checks and interpretation quality remain independent requirements.

## SI6.3 · Establish what the reviewer saw

Retain original producer assignments across revisions. Record the separately assigned reviewer, actual passages inspected against originals, decisive IDs including counterevidence, and the omission challenge with its finding. Check the request, every MUST reference, every graph reference and any additional decisive passage identified independently. Request-only inspection cannot establish the checklist duty. Actor labels alone cannot prove separate people, inspection or reviewer diligence.

Record prior exposure to the candidate as yes, no or unknown. Ordinary separate review need not be blind. For a blind first-pass claim require no prior exposure and trusted ordered events showing that the omission challenge was recorded before first viewing the candidate. Equal, missing or reversed positions cannot substantiate blindness. A shared workspace provides no intrinsic isolation guarantee.

The synthetic reference receipt models nonblind assignments from fixed examples. It provides no actual historical certification. In live use keep independently retained assignments and handoffs rather than calling this fixture builder.

## SI6.4 · Check continuity failures

Run `python3 -B -m unittest discover -s review/integrity -p test_continuity.py`. The [16 synthetic tests](../../review/integrity/test_continuity.py) exercise missing access confirmation, predecessor or receipt, skipped revisions, transferred approval, changed duty, altered dispatch, changed graph, verdict or need, incomplete inspection, producer overlap or removal, and blind ordering. The unchanged example and a harmless operational append pass. A graph-only repair with a retained REVISE and fresh final review passes. Reusing the earlier verdict or changing the catalog during repair fails.

Passing `access_checked=True` merely communicates an external prerequisite. It cannot substitute for the coordinator's current authorization and source checks. A caller that can fabricate the entire trusted record can also fabricate continuity.
