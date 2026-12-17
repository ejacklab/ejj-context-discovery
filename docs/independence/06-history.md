---
format_version: 1
id: ejj.context-discovery.ei-06
kind: principle
category: architecture-and-design
severity: consider
checks: []
references:
  - ejj.context-discovery.evaluator-independence-plan
  - ejj.context-discovery.ei-02
  - ejj.context-discovery.ei-03
  - ejj.context-discovery.ei-04
  - ejj.context-discovery.ei-05
  - ejj.context-discovery.ir-05
  - ejj.context-discovery.si-02
  - ejj.context-discovery.si-06
  - ejj.context-discovery.si-07
---
# Which decision survives a change?

**Wave 6 · Candidate v0.1** · [Plan](../plans/evaluator-independence.md) · [Continuity](../integrity/06-continuity.md) · [Operations](../integrity/07-operations.md)

## EI6.1 · Preserve evidence under its actual owner

Keep the [v0.2 fields](../integrity/02-shape.md) unchanged. Only `input` goes to Recovery. Retain permitted evidence separately from candidate edits. If a required check cannot be substantiated, withhold the corresponding assurance.

| Evidence | Existing record | Additional evidence to retain |
| --- | --- | --- |
| Coordinator · assignment | `caseId`, `revision`, phase from graph presence, `allowedSources`, `producers`, receipt reviewer | [Actual assignments](02-eligibility.md), aliases, contributions through every revision, current grants and original versions |
| Coordinator · sequence | Receipt coverage, handoff, repairs, final snapshot and review records including prior exposure and blind order | Actual dispatch, [ordered disclosures](03-exposure.md), saved first challenge and earlier exposure by assignee |
| Coordinator · resources | `budget`, ordered `lookups` and ledger of reservations, dispatches and outcomes | Reviewer attempt IDs and outcomes, replacements and remaining allowances after pending reservations |
| Evaluator · findings | `review.revision`, `reviewer`, `inspected`, `challenge`, `affected`, `reason`, `decision` and corrective `next` | [Originals inspected](04-coverage.md), decisive passages by need, uncatalogued leads, contrary evidence, uncertainty and dissent |
| Both · correction and clearance | Predecessor, REVISE snapshots, handoffs and fresh verdict | Repair assignee, affected claims, exact approved response including any summary and proposed outgoing copy |

## EI6.2 · Compare before reuse

Reconcile access, originals, [reviewer eligibility](02-eligibility.md), inspection and operations first. Strictly decode and validate. Compare the retained FORWARD to the actual coverage snapshot. Match its input to the recorded handoff, captured dispatch and each result input. Require consecutive revisions, cumulative contributors, each reviewed repair and the exact final graph and decision. Preserve strings and array order. Compare [outgoing wording](05-meaning.md) separately.

| Observed change | Decision |
| --- | --- |
| Material source, version, permission, catalog or need changes even under the same ID | Reopen coverage. Reassess dependencies within current access. Obtain a new FORWARD before interpretation. |
| Missing predecessor, dispatch mismatch or unverified assignment | Block reuse. Reconcile independently or repeat affected checks. |
| Graph or question alone repaired | Keep verified coverage. Preserve REVISE and require fresh final review. |
| Only outgoing words changed | Hold the changed response for review, including a paraphrase. |
| Only a lookup appended without material findings | Retain coverage after ledger reconciliation. |

**Synthetic replay.** Signed-sheet r2 FORWARD and r3 RELEASE matched. Changing one space at dispatch or editing the graph invalidated reuse. In a separate branch r3 omitted signature and deadline. With r3 REVISE retained, corrected r4 failed against the stale receipt and passed with a fresh final snapshot. These comparisons cannot authenticate a live assignment.

## EI6.3 · Resolve the disputed claim

Record both readings, need, original locator, applicable criterion, decision and reason. Compare each reading against the permitted originals. Keep dissent through repair. Withhold approval for unresolved review defects. A vote or a question to the user cannot settle a transcription error.

- **Omission or misreading.** One reading of signs n3 says the usher's pass removes all work. Show-1 opening checklist item 4 says “even if nothing changes.” The pass settles adjustment only. If the brief lost the duty, send Discovery a DISCOVER decision first. If the graph dropped or reversed a correctly supplied duty, send Recovery a REVISE decision. STOP if a necessary return or external read is unavailable.
- **Competing originals.** In the [East Hall control](../requirements/05-evidence.md), Desk rules v1 §2 requires a signed report and alternate §4 says none is due. Neither establishes precedence. Record both as a duty conflict and keep the inspection log requirement. With no remaining lead or essential user choice, a faithful graph can receive LIMITED. In the separate explicit replacement variant, amendment v3 §1 settles only the report. A reviewer insisting the log was waived must address the amendment's scope.

## EI6.4 · Reconcile an interrupted review

The [reviewer simulation](../../review/independence/attempts.py) stopped before dispatch when no reviewer was available. Record case, phase, revision and reason in coordinator history. Leave the evaluator's review absent.

After candidate disclosure to E, an interruption or timeout blocked replacement until attempt `a` closed. E's exposure remained recorded. Start `b` with eligible F, reassess F's own exposure and repeat inspection. The simulation rejected a late reply to `a`, a wrong actor or revision and a duplicate reply to `b`. Receipt alone cannot authorize delivery. If disclosure order was lost, withhold blindness. Access loss suspended reassignment for permission and coverage checks.

Reconcile each dispatched read and return once. Only a proven unsent cancellation frees capacity. In the ledger replay one lost and one successful read exhausted two slots. The lost read remained unavailable. A rejected repair spent the last return. Preserve charges through replacement. Pending attempts block reuse.

**Replay from the repository root** with the pinned upstream checkout configured. All 16 [continuity](../../review/integrity/test_continuity.py), five [operations](../../review/integrity/test_operations.py), two [wording](../../review/independence/wording.py) and two reviewer tests passed. The simulations exercise separate in-memory records. Durable recovery and historical independence remain unverified.

```sh
python3 -B -m unittest discover -s review/integrity -p test_continuity.py
python3 -B -m unittest discover -s review/integrity -p test_operations.py
python3 -B review/independence/wording.py
python3 -B review/independence/attempts.py
```
