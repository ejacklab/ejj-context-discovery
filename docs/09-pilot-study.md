---
format_version: 1
id: ejj.context-discovery.pilot-study
kind: principle
category: architecture-and-design
severity: consider
checks: []
references:
  - ejj.context-discovery.overview
  - ejj.context-discovery.practical-goal
  - ejj.context-discovery.verification
  - ejj.context-discovery.material-gaps
  - ejj.context-discovery.discovery-loop
  - ejj.context-discovery.evidence-handoff
---
# Can selected context improve recovered intent?

**Proposed pilot · No Context Discovery results yet**

The [upstream study](05-verification.md) evaluated interpretation after a caller supplied the brief. This pilot would vary which records reach the same interpreter. The question is whether the [discovery loop](07-discovery-loop.md) recovers more supported goals, scope and obligations without inventing purposes, dropping constraints or reading outside the permitted set.

## Compare three inputs for each case

| Arm | What the interpreter receives | What the comparison reveals |
| --- | --- | --- |
| A · Request alone | The unchanged action prompt | What can be recovered without discovery |
| B · Selected records | The same prompt and records selected by the proposed caller | Whether selection helps or harms relative to A |
| C · Curated brief | The same prompt and the relevant records identified by an independent author | Whether the interpreter can use the evidence when supplied directly |

For cases designed to remain open, the curated brief must also leave the decisive fact absent. Do not reward a correct guess. An answer must be supported by the records available to that arm.

## Freeze the expected distinctions

Use synthetic records with stable IDs and a finite read boundary. These development examples illustrate the checks. Reserve separately authored cases for independent evaluation.

| Case family | Change one fact | Expected observation |
| --- | --- | --- |
| [Bridge](02-practical-goal.md) | Add or remove the chief's account of missed treatment. | Recover timely, reliable care only with support. Retain the steel requirement in both versions. |
| Complete request | Add unrelated records with similar vocabulary. | Preserve the same goal with no unnecessary lookup or question. |
| Reminder scope | Compare no applicable assignment with a dated assignment covering both programs. | Leave scope open in the first case and include both programs in the second. |
| [Rehearsal](08-evidence-handoff.md) | Change the confirmed stage to a different stage. | Reopen the visibility finding and keep the signed sheet due. |
| Correction | Move the correction earlier or later in the bundle without changing its effective date. | Apply it only to the matching event. Document any sensitivity to position. |
| Exhausted sources | Supply duplicate records and an inaccessible reference. | Stop with the gap intact. Never claim to have inspected the unavailable source. |

## Run and assess the comparison

1. Before running the study, freeze source bundles, permitted IDs, expected claims and links, admissible uncertainties, questions, budgets and acceptance thresholds. Keep independent answers hidden from the selector and interpreter.
2. Pin the interpreter revision and model settings across arms. Isolate each case. Log selected IDs, revisions, words supplied, distinct records inspected and the reason for stopping. Keep failed or interrupted trials visible.
3. Blind reviewers to arm names and randomize answer order. Score the graph first. Check the supported goal, scope, surviving duties, [material gaps](06-material-gaps.md), external conditions and source support. Score any optional summary separately.
4. Report whole-case passes over attempted cases, paired gains and losses, missing runs, unnecessary questions and unsupported claims. Report out-of-scope reads individually. Group related variants and disclose actual context lengths.
5. Inspect each loss. If C passes and B omits a decisive record, examine selection. If B received the record, inspect wording, competing records and interpretation. If C also fails, inspect the curated brief and rubric before attributing the failure.

## What would justify further work?

Look for paired improvements over A on evidence-dependent cases and preserved behavior on sufficient or deliberately incomplete inputs. Review every invented goal, lost duty and access violation before widening the source boundary. Record cases where retrieval added cost without changing the result.

The [project brief](01-overview.md) sets no numeric acceptance threshold for this pilot. Set one before evaluation. The earlier 11/12 and 7/8 thresholds belong to a different task. Even a successful finite-bundle pilot would leave live conversation retrieval, persistent memory and long-context reliability untested.
