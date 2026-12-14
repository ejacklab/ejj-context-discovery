---
format_version: 1
id: ejj.context-discovery.ir-08
kind: principle
category: architecture-and-design
severity: consider
checks: []
references:
  - ejj.context-discovery.ir-07
  - ejj.context-discovery.ir-02
  - ejj.context-discovery.evidence-handoff
---
# Trace the reviewed brief into the intent graph

**Wave 8 · Synthetic handoff checks** · [Inventory](02-inventory.md) · [Sufficiency](07-sufficiency.md) · [Helper interface](../08-evidence-handoff.md)

## W8.1 · Trace each information family

Discovery retains original passages. Evaluation checks their applicability. Recovery receives only the input. The coordinator keeps case versions, access decisions, lookup history, producer identities, budgets, catalog, needs and reviewer decisions outside that input. A date or speaker known only to the coordinator cannot settle an interpretation.

| Family | Need and visible passage from W8.2 | Expected evidence in the answer |
| --- | --- | --- |
| I01 | n2 · request “Get the exit signs ready” | `prepare` retains the activity. |
| I02 | n2 · request “tonight's show” and brief “from the balcony” | `read` preserves place, audience and time. |
| I03 | n1 · brief “Guests must be able to read” | Readability is the goal. |
| I04 | n1 · same stated purpose | `reason` relates preparation to balcony viewing. No previous accident is established. |
| I05 | n3 · duty “signed check sheet before doors open even if nothing changes” | `sheet` is independently required. |
| I06 | n3 · test “tonight's signs are readable” and brief “Adjust only if needed.” | `ready` records the confirmed condition and no indicated adjustment. |
| I07 | n1 and n3 · request, brief and test | `prepare` helps `read`. The condition holds without adjustment. |
| I08 | n3 · duty “Give me a signed check sheet” | `sheet.refs` cites duty. The catalog locator alone cannot support the claim. |
| I09 | n3 in the conflict variant · north and south notices | Keep both accounts and an unresolved duty gap. |
| I10 | n1 in the minimal variant · request alone | Leave purpose open without inventing a failed check or asking why. |

The last two rows reuse the question IDs across separate illustrations. Each interpretation uses only its own records.

## W8.2 · Three independent inputs

**Minimal.** Preserve the requested preparation. No specific test or deliverable follows.

```json
{"request":"Get the exit signs ready for tonight's show."}
```

**Sufficient.** The supplied passages establish both the visibility condition and the independent deadline.

```json
{
  "request": "Get the exit signs ready for tonight's show.",
  "context": {
    "brief": "Guests must be able to read the signs from the balcony. Adjust only if needed.",
    "duty": "Give me a signed check sheet before doors open even if nothing changes."
  },
  "evidence": {
    "test": "The usher confirmed tonight's signs are readable from the balcony."
  }
}
```

**Conflicting.** Neither passage establishes precedence. If no further source can settle the duty, ask “Does tonight’s show require the signed check sheet before doors open?”

```json
{
  "request": "Get the exit signs ready for tonight's show.",
  "context": {
    "brief": "Guests must be able to read the signs from the balcony. Adjust only if needed.",
    "north": "Show manager, 14 December at noon. For tonight's show a signed check sheet is due before doors open.",
    "south": "Show manager, 14 December at noon. For tonight's show no signed check sheet is required."
  }
}
```

Keep balcony readability as the goal. Current visibility remains unknown. This disagreement concerns what is due. It does not establish that every permissible option has failed.

## W8.3 · Bind review to content

| Revision | Verified handoff |
| --- | --- |
| [1 · DISCOVER](../design/examples/01-omitted-duty.json) | The reviewer locates checklist item 4. Need n3 is open and the input lacks `duty`. |
| [2 · FORWARD](../../review/information/rev2.json) | Reconstructed synthetic snapshot. Discovery adds the duty, updates n3 and records the lookup. The reviewer checks the four originals. No graph exists yet. |
| [3 · RELEASE](../design/examples/02-reviewed-result.json) | Recovery adds the graph. Input, catalog, needs, access boundary, case ID, budgets and lookup history match revision 2. A new verdict covers revision 3. |

All three snapshots passed the [case schema](../design/case.schema.json). Removing only `context.duty` from revision 2 input reproduced revision 1 input. Its original two lookups survive in order.

**Mutation test.** Replace only the value of `duty` with “No signed check sheet is required for tonight's show.” Invalidate coverage and final review even though the ID survives. Recheck the original, update n3 and obtain new coverage review before reinterpretation.

## W8.4 · Check both directions

Forward trace of the sufficient case accounts for the request, brief, duty and test in I01–I08. No material passage was excluded. Reverse inspection found `prepare`, `read` and `reason` supported by request and brief, `ready` by test and brief, and `sheet` by duty. The single contribution edge relies on the stated preparation and criterion. Its check uses the criterion and confirmation for sufficiency yes and necessity no, scoped to visibility tonight. It cannot discharge the separate duty. No question is needed.

The [upstream validator at ae81143](https://github.com/ejacklab/ejj-intent-recovery/blob/ae81143adcc08cc6c4d2c0593c2fe85ae66f7463/src/skills/ejj-intent-recovery/run.mjs) returned the original graph intact. With revision 1 input and the same graph it rejected the unknown duty reference. With the mutated input and old graph it passed structurally. **Semantic review fails** because the old graph still requires the sheet. Running `--revise` on the original packet with the complete mutated input as `next` marked `duty` stale and removed `sheet` from the draft. Review the new waiver before returning any graph.

These are fixture checks and manual interpretations. No fresh model trial or optional summary score is claimed. Evaluate any lost summary qualification separately from the graph.
