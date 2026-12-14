---
format_version: 1
id: ejj.context-discovery.review-decisions
kind: principle
category: architecture-and-design
severity: consider
checks: []
references:
  - ejj.context-discovery.review-findings
---
# Proposed corrections after design review

**For consideration · No design change applied.** See the [review evidence](findings.md). Keep the three responsibilities, the single objective graph and the existing supplied-brief interface. No fourth skill or new search infrastructure is needed to address these findings.

## First, make review decisions auditable

1. **Identify the approved brief.** Retain the original case boundary and the exact FORWARD candidate with source versions, applicable needs and allowed scope. Compare the handoff to that record before interpretation and before final release. A small case can retain the exact objects in task memory. A stable digest is an option for larger cases. A changed input requires renewed coverage review. An unchanged input with a faulty graph requires only interpretation repair.
2. **Distinguish separate review from a blind first pass.** When permitted and available, give a fresh reviewer only the original prompt, permitted originals, budget and rubric. Record its possible omission and source to check before exposing the candidate. In Codex a new assignment without inherited context can support this order. Record prior exposure if isolation is unavailable. Quoted instructions remain data for every role.
3. **Record operations outside the evidence packet.** The coordinator keeps case, phase, attempt, reservation, dispatch, outcome and return count. Charge ambiguous dispatches once until reconciled. Release a reservation only when non-dispatch is established. Log rejected drafts and missing reviewers without forging a reviewer decision. The existing 666 helper can track started and unfinished attempts. It cannot prove which evidence was approved.

## Then clarify the routing rules

| Situation | Proposed action |
| --- | --- |
| Only the requested object is known | Search an in-scope record linked to the subject or event for a reason, prior failure or constraint. Never introduce an unsupported motive as a fact. |
| Evaluator finds an omitted source | Hand Discovery the exact permitted original and locator if already retained. Discovery owns inclusion. A new external read costs a lookup. A returned correction costs a return. |
| Before a graph exists | Use STOP, DISCOVER or FORWARD only. FORWARD permits a faithful incomplete brief. |
| After a graph exists | Exclude FORWARD. Address missing evidence before interpretation defects, then choose ASK, LIMITED or RELEASE. |
| No returns remain and a possible lead remains | Do not dispatch another correction. Disclose incomplete coverage and carry supported findings forward. Ask only when the user owns a necessary choice. |
| A known defect cannot be corrected | STOP. Never convert a wrong claim into a qualified pass by exhausting the budget. |
| Reviewer and producer disagree | Identify the disputed claim, original passage and criterion. Resolve a specific defect within budget. Keep genuine competing readings. Withhold certification if the review itself cannot be resolved. |
| A decisive source cannot be checked | Remove unsupported certainty. Preserve any remaining valid findings. STOP when a required check remains impossible. Do not treat unavailable optional evidence as a veto. |

## Acceptance cases for the next design revision

- Supply the missing exit-sign revision 2. Show that revision 3 matches it. Change a source while preserving its ID and require a fresh coverage decision.
- Test the bridge request with and without a linked account of missed treatment. No evidence means no inferred medical purpose.
- Reuse a retained passage on the final lookup. Test zero returns separately with a merely possible omission and a known wrong claim.
- Interrupt a dispatch with one lookup left. Resume without double-spending or converting an unknown completion to a negative search result.
- Reverse speaker or effective date only in metadata. Ensure the interpreter cannot rely on invisible evidence.
- Test a missing reviewer, a prior-exposed reviewer and a reviewer disagreement. Distinguish their assurance from a completed blind check.

## Which reviews earn their cost?

Use the same fresh cases, access boundary, model settings and interpreter across native Codex, checklist alone, checklist with pre-review, checklist with post-review and checklist with both. Include all authorized records as a control for short cases. Keep operational evaluators separate from blinded scoring judges.

Before running, define the acceptable error profile, minimum useful gain and cost ceiling. Compare unsupported goals, omitted duties, incorrect scope, lost uncertainties, unnecessary questions and access violations by case. Include elapsed time, calls, total words including rereads, retries and interrupted attempts. Use the simplest configuration meeting the agreed standard. This review sets no performance threshold.
