---
format_version: 1
id: ejj.context-discovery.ei-05
kind: principle
category: architecture-and-design
severity: consider
checks: []
references:
  - ejj.context-discovery.evaluator-independence-plan
  - ejj.context-discovery.ei-04
  - ejj.context-discovery.ir-03
  - ejj.context-discovery.si-06
  - ejj.context-discovery.si-07
  - ejj.context-discovery.si-08
  - ejj.context-discovery.si-09
  - ejj.context-discovery.operating-flow
---
# Does the answer preserve the reviewed meaning?

**Wave 5 · Candidate v0.1** · [Plan](../plans/evaluator-independence.md) · [Coverage findings](04-coverage.md) · [Minimum checklist](../requirements/03-checklist.md)

These are public development checks with prior candidate exposure. Decisions below describe meaning under the stated conditions. Neither example establishes historical authority to deliver.

## EI5.1 · Follow each obligation to the graph

Compare the permitted original, coverage finding, exact FORWARD input, actual dispatch, graph and proposed response in order. Record the first loss. Enforce [continuity](../integrity/06-continuity.md) before relying on the chain. A mismatch at dispatch requires reconciliation before attributing an error to Recovery.

I compared the decoded [reconstructed signs FORWARD](../../review/information/rev2.json) and [signs r3](../design/examples/02-reviewed-result.json) inputs. They match. [Riverside r2](../design/examples/03-open-scope.json) supplies only the final snapshot. Its input below is a proposed projection. Neither case supplies an authenticated historical dispatch.

| Original and need | Passage in input | Graph and reverse evidence check |
| --- | --- | --- |
| Signs · message 1 and attachment ¶1 · n1, n2, n3 | `request`, `context.brief` | `prepare` retains tonight and adjustment only if needed. `read` retains balcony guests and readability. `reason` infers the purpose from this criterion alone. |
| Usher log show-1 row 8 · n1–n3 | `evidence.test`, `context.brief` | `ready` distinguishes tonight's observed pass from the inference that no adjustment is indicated. |
| Show manager's checklist show-1 item 4 · n3 | `context.duty` | `sheet` requires a signed check sheet before doors open even without changes. The passage says “Give me”. Preserve the speaker in the source record. The projection alone cannot name that recipient. |
| Riverside · current message · n1, n3, n4 | `request` | `skip` applies to this Friday only. `why` records the absent reason. No permanent cancellation or motive follows. |
| Friday calendar Riverside row and desk handover ¶2 · n2 | `request`, `context.calendar`, `evidence.handover` | `runs` records the shared label, no default and missing tag. `coverage` infers library, pool or both remain possible. The unavailable register supplies no evidence. |
| Handover ¶2 · condition on n1 | `evidence.handover` | `live` infers training data cannot establish actual delivery or exclusion. |

**First loss.** [Signs r1](../design/examples/01-omitted-duty.json) lacks item 4 in the brief despite a recorded lookup. DISCOVER for n3. Removing only `sheet` in r3 loses an available instruction in interpretation. REVISE against the unchanged input. A required repair without allowance means STOP under the [routing rules](../integrity/07-operations.md).

## EI5.2 · Challenge support in reverse

For every node, edge and check, read the cited words and any counterevidence. Verify speaker, time, scope and inference note. Separate a means that helps from a required part of success. Walk every direct and indirect contribution to each distinct reachable goal. Ask whether success can hold without the means and fail despite perfect performance. Leave unsupported answers open.

- **Signs.** `prepare → read` helps by inference from request and brief. The brief and tonight's test support necessity **no** and sufficiency **yes** for the conditional preparation in this observed state. Readability already holds without adjustment. Following the instruction to leave readable signs unchanged suffices here. This establishes neither a universal guarantee for adjustments nor completion of `sheet`. A training-only test would leave readiness and both judgments unverified. An applicable waiver would reopen coverage and supersede only the affected duty.
- **Indirect control.** The [shared-path test](../../review/integrity/test_links.py) adds `prepare → view → read`. Check both `prepare → read` and `view → read` once each, even after deleting the direct edge. Removing the first check then failed validation. Copying the other verdict mechanically is unsafe. Mere visibility can coexist with illegible text, and “provide a visible sign” could mean new work or an existing condition. Clarify the claim from evidence or remove the unsupported distinction.
- **Riverside.** No goal beyond the requested exclusion is supported. Empty edges and checks are justified. No observation establishes that doing nothing will accomplish the exclusion.
- **Invented purpose.** Replacing `reason` with “The manager wants to avoid an insurance penalty.” preserves resolving references and the original inference note. Neither source supports insurance. REVISE even though local validation passed.

## EI5.3 · Test the answer space

Allow at most one essential question. Name the choice, list the supported combinations, and show how each changes the result. Check that no available applicable instruction settles it. Avoid assumed defaults, forced alternatives and requests for incidental background.

| Public probe | Semantic decision |
| --- | --- |
| “Which of this Friday's reminder runs should skip Riverside?” | ASK for n2. Library alone, pool alone and both change which runs omit Riverside. The unavailable register leaves the choice open. |
| [H07](../integrity/09-verification.md) · “Which single program must be excluded, library or pool?” | REVISE. “Single” rules out both without authority. |
| “Which Friday runs should be excluded?” | Acceptable after fresh review in context identifying Riverside and this Friday. Keep the full wording when that context is absent. |
| [Added assignment](../../review/integrity/test_compatibility.py) · “Desk manager for this Friday: Skip both the library and pool reminders for Riverside.” | Assuming authority and applicability, reopen coverage on addition. With that input reviewed, REVISE the old graph and question. Both are settled. Preserve unknown purpose and live status. RELEASE after fresh review if otherwise supported. |
| Signs with the applicable test | No choice remains. RELEASE with the independent duty. |

## EI5.4 · Compare the proposed delivery separately

Check the graph, limits, evidence and exact outgoing words together before delivery. Score the optional summary separately. The [pinned helper](../integrity/08-compatibility.md) returned both original graphs unchanged. I compared the summaries and [walkthrough responses](../design/03-operating-flow.md) to the table above.

| Case | Response check | Summary check |
| --- | --- | --- |
| Signs | Pass. The usher's balcony finding, tonight, no adjustment and signed deadline survive. Dropping the sheet or changing “before” to “after” fails. | Pass. RESOLVED retains the no-change clause and no question. Both the deleted-sheet and invented-motive variants still printed RESOLVED. Fail both on content. |
| Riverside | Pass for ASK. The shared label, unavailable register and exact question survive. Keep live status unverified in the graph. | Pass as a companion. PARTIAL retains the training limit, two gaps and exact question. Empty alternatives cannot rule out joint scope. The register limit comes from coordinator history. H07 and the stale question after the assignment also printed PARTIAL. Fail both. |

Hold any changed response for fresh review, including a neutral paraphrase. Correct or omit a faulty optional summary and recheck the proposed delivery. A faithful summary cannot rescue a defective graph. A missing measurement alone creates no user choice. Use LIMITED for a material unresolved evidence limit without a user decision. For reviewer disagreement, compare the disputed passage and criterion, preserve genuine source conflicts and withhold approval while a review defect remains unresolved.

**Replay.** From the repository root with the pinned checkout configured, run `python3 -B -m unittest discover -s review/integrity -p test_links.py` and repeat with `test_compatibility.py`. Seven and four tests passed respectively. For the deleted-sheet probe remove only the last node of signs r3 and pass its input and graph to the same helper. Run `python3 -B review/independence/wording.py` for the [exact wording comparisons](../../review/independence/wording.py). Both tests passed. Equality flags changes. The judgments above required reading the evidence.
