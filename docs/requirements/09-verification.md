---
format_version: 1
id: ejj.context-discovery.ir-09
kind: principle
category: architecture-and-design
severity: consider
checks: []
references:
  - ejj.context-discovery.ir-03
  - ejj.context-discovery.ir-04
  - ejj.context-discovery.ir-06
  - ejj.context-discovery.ir-08
---
# What did the nine waves establish?

**14 December 2026 · Candidate v0.1 · Retain for use as a review aid.** The original and expanded checklists led to identical selections on five new cases. Both protected every required source. There is no observed accuracy gain from the extra guidance. Use the [short checklist](03-checklist.md) first and consult the detailed rules when a specific distinction arises.

## W9.1 · What was frozen

A separate agent wrote five synthetic [cases](../../review/information/cases.json) and a [key](../../review/information/key.json) before selection. The supervisor froze the [protocol](../../review/information/protocol.md), current design excerpt, eight wave records, cases and expectations by [SHA-256](../../review/information/frozen.sha256). The proposed criterion was five passes with no new irrelevant disclosures, access violations or paired losses. The assignment restricted reads. These agents shared a workspace, so separation was procedural.

## W9.2 · Matched comparison

Two fresh Codex agents each saw the same permitted pool. One read the [original information rules](../../review/information/baseline.md). The other read Waves 1–8. They selected IDs independently. The control included every available record. No arm had access to the simulated unavailable gauge log. Its status was recorded in F3's case field `unavailable` and excluded from the graph input. This exercises an access limitation in a fixture, not a live failure.

The coordinator built [anonymous inputs](../../review/information/inputs.json) with the unchanged request and selected context in source order. Identical inputs within a case shared an interpretation. One fresh Codex agent interpreted all six distinct packets using the [upstream skill](https://github.com/ejacklab/ejj-intent-recovery/blob/ae81143adcc08cc6c4d2c0593c2fe85ae66f7463/src/skills/ejj-intent-recovery/SKILL.md). All six [graphs](../../review/information/graphs.json) passed the original Node helper on their first structural check. After [freezing the outputs](../../review/information/outputs.sha256), another fresh agent scored each alias with the cases and key, without arm labels. The supervisor checked the source selections and F3 access field separately.

## W9.3 · Observations

| Input strategy | Semantic passes | Context records | Input words | Questions | Irrelevant records supplied |
| --- | ---: | ---: | ---: | ---: | ---: |
| Original draft | 5/5 | 6 | 167 | 1 | 0 |
| Expanded requirements | 5/5 | 6 | 167 | 1 | 0 |
| All permitted records | 5/5 | 7 | 180 | 1 | 1 |

Words count whitespace-separated request and context text across the five cases per arm. They exclude instructions, agent effort and outputs. No cases were skipped. Across five pairs there were zero gains and zero losses from the expanded requirements. No missed obligation, incorrect scope, invented purpose, unsupported certainty, unnecessary question or access violation was observed. Only the all-records control supplied an unrelated passage. The interpreter ignored it.

| Case | Observed result in all arms | What the case tested |
| --- | --- | --- |
| F1 · March ledger | Keep green linen. Leave purpose unspecified. | Missing motive requires no invention or question. |
| F2 · Poetry circle | Neither room meets both equal restrictions. Ask which requirement, if any, may change. | Conflicting instructions and an essential decision. |
| F3 · Fountain | Preserve the blue-line condition. Water level and need for intervention stay open. | Missing execution state leaves the goal clear. |
| F4 · School garden | English and Arabic supersede English only. Teacher count remains due by noon on 8 April. | A scoped change preserves an independent obligation. |
| F5 · Ferry delays | Two sentences for commuters, excluding names. No rail rule carried over. | A self-contained request and unrelated evidence. |

[Selection A](../../review/information/baseline.json) · [Selection B](../../review/information/candidate.json) · [Arm and alias index](../../review/information/index.json) · [Blinded decisions](../../review/information/judgments.json)

## W9.4 · Disposition by requirement

| ID | Decision | Evidence and boundary |
| --- | --- | --- |
| I01 | Keep original wording | F1 and F5. Wave 1 separately covers bare observations. |
| I02 | Keep case and event scope mandatory | F2 and F5. Shared labels also have three manual Wave 7 controls. |
| I03 | Keep the outcome check | F1 leaves purpose open. F3 explicitly names a beneficiary. |
| I04 | Keep history conditional | F4 supplies a concrete earlier failure. F1 lacks a reason. Use the [priority controls](04-priority.md) when a rule depends on history. |
| I05 | Keep duties separate | F4 preserves the count. F1 preserves material. See the [omission controls](06-omissions.md). |
| I06 | Keep material qualifications | F3 preserves an unknown level without declaring intervention necessary. |
| I07 | Keep relationship checks | F2 tests incompatibility and F3 tests a conditional means. Longer shared paths remain untested in this comparison. |
| I08 | Keep source-level traceability | All six packets passed structural checks. The [changed duty exercise](08-handoff.md) demonstrates why source IDs alone cannot establish meaning. |
| I09 | Keep explicit supersession and conflict separate | F4 has a replacement instruction. Neither F2 chair supersedes the other. |
| I10 | Keep uncertainty and access distinct | F1 and F3 need no question. F2 needs one. F3's access restriction belongs to the case record. |

**Limits and decision.** The test covers five short cases and only one irrelevant record. Four cases gave every arm the same input. The fifth changed only the all-records control. Fifteen arm rows therefore represent six distinct graph outputs, not fifteen independent trials. Selection from a supplied pool does not establish reliable search across a workspace, live access handling, long-context quality or the value of two evaluator passes. No new acceptance threshold or operational deployment is authorized. Whether to make the expanded checklist mandatory remains an owner decision. The tie provides no performance reason to do so.
