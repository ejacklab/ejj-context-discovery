---
format_version: 1
id: ejj.context-discovery.evidence-handoff
kind: principle
category: architecture-and-design
severity: consider
checks: []
references:
  - ejj.context-discovery.objective-graph
  - ejj.context-discovery.intent-recovery-loop
  - ejj.context-discovery.material-gaps
  - ejj.context-discovery.discovery-loop
  - ejj.context-discovery.pilot-study
---
# Pass evidence to Intent Recovery without losing its source

**Proposed caller behavior · Existing supplied-brief interface**

The [discovery caller](07-discovery-loop.md) would select relevant records. The [Intent Recovery skill](https://github.com/ejacklab/ejj-intent-recovery/blob/ae81143adcc08cc6c4d2c0593c2fe85ae66f7463/src/skills/ejj-intent-recovery/SKILL.md) already accepts a plain request or a structured input. The model interprets that input. The Node.js helper validates a packet containing both the input and the resulting graph.

## Build the input

| Field | Meaning | Preservation rule |
| --- | --- | --- |
| `request` | Current action prompt | Preserve the original wording. Reserve the ID `request` for this field. |
| `context` | Optional map of named background records | Keep the applicable scope, wording and corrections. Use a unique ID for each record. |
| `evidence` | Optional map of named supporting or conflicting observations | Preserve the subject, speaker and time when known. Use nonempty text and avoid ID collisions across maps. |

A caller could keep a separate lookup from source ID to record location and revision. Keep retrieval diagnostics outside the validation packet. A reference explains where a claim came from. It cannot certify the source's truth or authority.

## Worked input for a rehearsal

This synthetic example has two duties. The user cares about seeing the marks and still needs a signed check sheet.

```json
{
  "request": "Prepare the stage marks for Friday's rehearsal.",
  "context": {
    "need": "The dancers need to see the marks from the wings. Repaint only if needed.",
    "duty": "Give me a signed check sheet before Friday's rehearsal even if nothing changes."
  },
  "evidence": {
    "past": "At Thursday's rehearsal the dancers could not see the marks from the wings.",
    "check": "The dancers confirmed that the marks are visible from the wings for Friday's rehearsal."
  }
}
```

## Example graph for that input

```json
{
  "nodes": [
    {"id":"prep","roles":["request"],"text":"Prepare Friday's stage marks. Repaint only if needed.","refs":["request","need"]},
    {"id":"seen","roles":["goal"],"text":"Dancers can see the marks from the wings on Friday.","refs":["need","request"]},
    {"id":"why","roles":["reason"],"text":"Dancers could not see the marks from the wings on Thursday.","refs":["past"]},
    {"id":"visible","roles":["state"],"text":"Friday's visibility is confirmed. No repainting is needed.","refs":["check","need"],"basis":"inference","note":"The dancers verified the condition for leaving the marks unchanged."},
    {"id":"sheet","roles":["request","limit"],"text":"Provide a signed check sheet before Friday's rehearsal even if nothing changes.","refs":["duty"]}
  ],
  "edges": [
    {"from":"prep","to":"seen","type":"helps","refs":["request","need"],"basis":"inference","note":"The brief identifies visibility from the wings as the purpose of preparing the marks."}
  ],
  "checks": [
    {"from":"prep","to":"seen","sufficiency":"yes","necessity":"no","refs":["need","check"],"basis":"inference","note":"The dancers already see the marks for Friday. Leaving them unchanged satisfies the stated visibility requirement."}
  ],
  "question": null
}
```

## Check and revise the handoff

Combine the first JSON object under `input` and the second under `graph` in a packet. From the upstream [skill directory](https://github.com/ejacklab/ejj-intent-recovery/tree/ae81143adcc08cc6c4d2c0593c2fe85ae66f7463/src/skills/ejj-intent-recovery), use Node.js 24 and pass the packet on standard input to `node run.mjs`. The optional `--v01` flag returns the earlier summary.

The helper should list `visible` in `review.conditions` and return an empty `review.intentGaps`. Follow `visible` back to `check` and `need`. The [graph](03-objective-graph.md) retains the independent `sheet` duty even though visibility is confirmed. Passing validation checks structure and source references. A reviewer still needs to assess the meaning.

If the check turns out to concern a different stage, withdraw its support for Friday. Revisit `visible` and the preparation check. The goal and signed sheet survive. Without a valid observation, repainting becomes unverified. This is a [state change](06-material-gaps.md), so there is no reason to ask the user what visibility means.

For revisions, the upstream helper accepts a prior packet with `next` and optional `withdrawn` IDs via `--revise`. Review its draft against the new records through the [interpretation loop](04-intent-recovery-loop.md). The [pilot](09-pilot-study.md) would score whether that revision preserved unaffected obligations.
