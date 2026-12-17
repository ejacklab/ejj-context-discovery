---
format_version: 1
id: ejj.context-discovery.ei-09
kind: principle
category: architecture-and-design
severity: consider
checks: []
references:
  - ejj.context-discovery.integrity-results
  - ejj.context-discovery.ei-03
  - ejj.context-discovery.ei-06
  - ejj.context-discovery.ei-08
---
# Audit and recommendation

**14 December 2026 · Revise the proposed evaluator procedure before acceptance.**

Keep the [v0.2 independent semantic review requirement](../integrity/README.md). The [comparison](08-comparison.md) gives no reliable basis for requiring a blind first pass on every request or for allowing a producer to certify its own work.

## EI9.1 · Reconstruct decisions independently

The [auditor](../../review/independence/audit.md) had no prior production or grading role. The sampled Fern case went from selected A and B through pre3 FORWARD to graph3 and post3 ASK. The question allowed all three photographs. Both judges accepted it. Both staged reviewers recorded the material risks before receiving their candidate. Their assignments support the recorded sequence. No control establishes absence of all previous exposure.

The first final-only packet contained a preliminary loan graph. The coordinator preserved the earlier packet and review, then obtained a new review of the completed version. Only the latter entered scoring. This is a real handoff failure during a synthetic study. An equality check after review prevented using the stale assessment. Waiting for completion before dispatch would have avoided the extra review.

## EI9.2 · Reconcile the evidence

The [trial ledger](../../review/independence/trial/assignments.csv) accounts for four frozen proposals across three conditions, six workflows across two families and two judges scoring sixteen answers each. All scheduled outputs arrived. The superseded review batch adds one turn and two replaced judgments, with no extra scored cases. No planned arm was skipped or abandoned. No unauthorized external read was reported. Tool-level access auditing and durable event integrity were outside this study.

The four terminal-route comparisons per condition are narrower than the key's full sequence. X08 is unsuitable as an uncontested positive control. The author assumes a user choice is required. Both judges raised a different concern about preserving ownership. X08 and X09 differ in ownership wording as well as question wording after paraphrase. Comparisons across review conditions used the same text within each item, but the two variants do not isolate the question alone. Preserve both results and retire the pair from fresh testing.

## EI9.3 · Map obligations to evidence

| Obligation | Positive evidence | Counterexample | Limit and disposition |
| --- | --- | --- | --- |
| Separate production, oversight and review | Distinct selector, interpreter and reviewer on X04 | Alias and reviewer-written correction in Wave 2, X09 | Record contributors across revisions. Concealed collaboration in pair 17 remains undetectable from identical records. |
| Support any blind claim | Room C challenge before disclosure | Inherited H07 answer and falsely declared clean history | Require corroboration. Describe the observed order when prior exposure is unknown. |
| Inspect decisive authorized originals | Alder policy and loan A–C | Request-only inspection, revoked grant | Withhold approval when necessary evidence cannot be checked. Equality cannot prove completeness. |
| Preserve meaning and options | X05 retains both date entries | X02 omitted K8, X09 excluded Fog | Trace every duty and option in both directions. Reject a conflicting question. |
| Distinguish choice from open detail | Riverside admits joint scope | X08 disputed need to ask | Establish which decision the user must own. Do not invent a preference or authority to choose. |
| Retain uncertainty and contrary evidence | East Hall preserves a conflict | X10 borrower identity and X15 inferred need | Preserve dissent. Use neutral wording and review the change before delivery. |
| Match evidence, phase and verdict | X04 complete handoff | Early loan packet and X09 ASK despite detected narrowing | Block mismatches, invalidate stale decisions and recheck all changed text. |
| Reconcile interrupted work | Replacement reviewer and retained dispatch history | Timeout, late response, exhausted return | Charge actual attempts once. Missing review cannot authorize delivery. Recovery tests use in-memory state. |
| Evaluate without answer leakage | Separate judges and locked scores before key disclosure | Public development cases and recognizable formats | Do not reuse revealed keys for fresh comparisons. No estimate of general accuracy. |

## EI9.4 · Required changes before another candidate decision

1. **Stop on a contradictory verdict.** If the rationale identifies an unresolved material defect in the proposed graph or question, block ASK, LIMITED and RELEASE. A replacement question belongs to the producer. Use REVISE for adequate evidence, DISCOVER for missing evidence and STOP if correction cannot proceed. If a reviewer supplies the replacement text, assign another eligible reviewer. Test X09 against an unchanged neutral question.
2. **Freeze only finished work.** Wait for a completion signal, capture exact output and proposed wording, then give the reviewer that immutable copy. Compare again before dispatch. Require a new check on any change. Repeat with a producer that edits the file between initial write and completion.
3. **Repair the experimental controls.** Keep wording identical except for the intended change. Validate ownership and test delegated choice separately from explicit user selection. Independently check the key before use. Predefine acceptable uncertainty, useful improvement and cost limits before attempting a comparison that could change policy.

Use the [assignment templates](03-exposure.md) and [decision and recovery rules](06-history.md) as working guidance. An additional reviewer can supply independent evidence when resolving a concrete disputed passage or replacing a contributor. These observations establish no general advantage from adding another reviewer to every case. The safeguards above remain proposals for testing. Owner adoption and production deployment are separate decisions.
