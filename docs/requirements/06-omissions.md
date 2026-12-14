---
format_version: 1
id: ejj.context-discovery.ir-06
kind: principle
category: architecture-and-design
severity: consider
checks: []
references:
  - ejj.context-discovery.ir-03
  - ejj.context-discovery.ir-04
  - ejj.context-discovery.ir-05
  - ejj.context-discovery.practical-goal
  - ejj.context-discovery.information-requirements-plan
---
# What could a plausible reading have missed?

**Wave 6 · Omission checks** · [Checklist](03-checklist.md) · [Priority](04-priority.md) · [Evidence](05-evidence.md) · [Plan](../plans/information-requirements.md)

## W6.1 · Start from a named event

Ask “What happened at this crossing that led the chief to request a stronger steel bridge?” Check the chief’s account attached to this request for the original incident, earlier attempts and their consequences. Searching only for hospital delays would presuppose a motive. Without the account, retain the requested work and mark the practical purpose open (I03). Do not require the chief to explain why.

## W6.2 · Challenge a seemingly complete brief

Even if the proposed reading reports no gaps, compare it with the original request. Name one omitted fact most likely to change scope, success or a duty. For a single reminder skip, cancellation of the recurring subscription could affect later runs. Inspect the applicable desk rule on one-time exceptions, including the adjacent restrictions, once. Cite the operative passage or record the failed check and leave its effect open. If supplied, inspect it directly. A delivery receipt cannot establish subscription policy, so this question warrants no live queue lookup.

## W6.3 · Check for lost meaning

| Check | What Evaluation should preserve |
| --- | --- |
| Joint objectives | Trace each compatible end to its evidence. Test a shared means against each end separately (I03, I07). |
| Shared labels | Match event, people and period. Keep common scope and allow multiple matches unless a rule requires exclusivity (I02). |
| Prior failures | Identify what failed and which capability success requires. Promote the historical question if it changes that capability or a duty (I04, I05). |
| Conditional changes | Compare the trigger with the applicable observation. Keep an unverified trigger open. Check for contrary evidence and scoped corrections (I06, I09). |
| Independent deliverables | Assume the main goal already holds. Retain each separately required report, deadline or continuing restriction (I05). |

## W6.4 · Remove one passage and reread

Manual comparison of two synthetic cases. I held the request fixed, removed one record from each full set in turn and traced each surviving conclusion to the remaining text. The named rows below are the source locators. The bridge pair uses [R1 and R2](../02-practical-goal.md). No model benchmark was run.

| Case | ID | Original passage |
| --- | --- | --- |
| Bridge | `request` | “Build us a stronger steel bridge.” |
| Bridge | `account` | “When the crossing closes, villagers miss treatment at the hospital. We need them to get care in time, every time.” |
| Reminder | `request` | “Skip Alder Court’s food share reminder this Thursday only.” |
| Reminder | `rule` | “Food share desk policy for this Thursday’s exceptions. Keep recurring subscriptions intact.” |
| Reminder | `notice` | “The Alder Court reminder names the wrong gate this Thursday. Skip it so residents do not travel to the wrong gate.” |
| Reminder | `extra` | “The packing room has blue shelves.” |

| Case and removal | Lost conclusion | Supported reading |
| --- | --- | --- |
| Bridge, full | None | Stronger steel bridge requested. Closures explain the need for timely, reliable care. |
| Bridge, remove `account` | Missed treatment and the care objective | Stronger steel bridge requested. Purpose open. |
| Reminder, full | None | Skip once to avoid a wrong-gate trip. Preserve recurring subscriptions under the desk rule. |
| Reminder, remove `rule` | Independent policy requiring subscription preservation | Skip once to avoid a wrong-gate trip. The request still gives no permission to cancel future reminders. |
| Reminder, remove `notice` | Wrong-gate rationale | One-time skip and subscription protection remain. |
| Reminder, remove `extra` | No material conclusion | Same as full. Exclude the shelf detail. |

The two cases show why an omission check must test both inferred purpose and explicit obligations. A correct action alone can survive the loss of either.
