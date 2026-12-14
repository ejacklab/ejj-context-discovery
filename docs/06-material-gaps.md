---
format_version: 1
id: ejj.context-discovery.material-gaps
kind: principle
category: architecture-and-design
severity: consider
checks: []
references:
  - ejj.context-discovery.practical-goal
  - ejj.context-discovery.intent-recovery-loop
  - ejj.context-discovery.verification
  - ejj.context-discovery.discovery-loop
  - ejj.context-discovery.evidence-handoff
---
# Which missing facts justify discovery?

**Proposed decision rule · Based on the supplied-brief release**

Before seeking a record, name the claim it could change. Compare two plausible answers to the missing fact. If the intended outcome, scope and obligations stay the same, preserve the uncertainty and return the supported interpretation.

## Read the graph before asking for more

The [existing helper](https://github.com/ejacklab/ejj-intent-recovery/blob/ae81143adcc08cc6c4d2c0593c2fe85ae66f7463/docs/releases/supplied-brief.md) exposes node IDs in `review.intentGaps` and `review.conditions`. Follow each ID to its node and sources. A `gap` describes missing meaning. A `state` describes a condition relevant to success. Neither list, by itself, is a search request.

| Situation | What changes across plausible answers? | Proposed response |
| --- | --- | --- |
| [Bridge request](02-practical-goal.md) with no account of the original problem | Medical access and freight access imply different beneficiaries and success conditions. | If a relevant authorized brief exists, inspect it. Otherwise preserve the bridge request and unknown purpose. |
| [T6 reminder runs](05-verification.md) | Excluding one program or both changes coverage. | Check an applicable assignment. If still open, ask which runs are covered. |
| A signed report is required even if captions are readable | Readability changes the need for adjustment. The goal and reporting duty stay fixed. | Keep the state unverified when necessary. Do not seek an observation just to establish intent. |
| A dispatch receipt is missing for a clearly scoped change | Delivery status affects execution. The one-time exclusion stays the same. | Report the unknown state without expanding the inquiry. |
| A later record withdraws a duty for a different venue | The current venue's obligation stays the same. | Keep the original duty. Do not apply the withdrawal across venues. |
| Two applicable records disagree over whether a duty was withdrawn | The answer determines whether a deliverable remains due. | Preserve both records and seek an applicable correction if available. Otherwise identify the unresolved decision. |

## Decide between stopping, looking and asking

1. **Stop** when the [current interpretation](04-intent-recovery-loop.md) answers the request, or when further evidence could only fill an execution detail. A missing reason alone does not require a question.
2. **Look** when a particular source within the permitted scope could distinguish materially different interpretations. Record the affected claim, the evidence already available and what would settle it.
3. **Ask** when the user must resolve a material choice the records cannot settle. For T6, “Which of this Thursday’s reminder runs should exclude Alder Court?” preserves the possibility of both.
4. **Leave open** anything unsupported when no further authorized source or essential question is available. State the limit of the search. Failure to find a record cannot prove the event never occurred.

See the [proposed loop](07-discovery-loop.md) for stopping behavior and the [handoff](08-evidence-handoff.md) for how the caller can preserve source IDs.
