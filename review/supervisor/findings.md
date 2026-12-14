---
format_version: 1
id: ejj.context-discovery.review-findings
kind: principle
category: architecture-and-design
severity: consider
checks: []
references:
  - ejj.context-discovery.review-progress
  - ejj.context-discovery.skill-architecture
  - ejj.context-discovery.information-model
  - ejj.context-discovery.operating-flow
  - ejj.context-discovery.pilot-study
  - ejj.context-discovery.review-decisions
---
# Review of the three-skill design

**14 December 2026 · v0.1 · In scope. Revise before relying on independent approval.**

The design keeps Codex responsible for investigation and preserves the existing interpreter. It can represent a well-supported goal, an unknown condition or an essential choice. The biggest gap is how the coordinator proves that the final interpretation used the evidence actually reviewed. No new retrieval engine is justified by this review.

[Recommended revisions and acceptance cases](decisions.md) · [36 checkpoint summaries](progress.md) · [Observed checks](observations.txt)

## Findings that affect a decision

### 1. High · A final verdict can outlive its evidence

[Information model, lines 90–92](../../docs/design/02-information-model.md#review-record) requires prior decisions to be retained separately. [Walkthrough A, lines 114–116](../../docs/design/03-operating-flow.md#walkthrough-a--a-passed-check-and-a-surviving-duty) describes a FORWARD at revision 2. Only revisions 1 and 3 have example files. Nothing in the final snapshot identifies the exact revision 2 brief that passed coverage.

I reversed the reporting instruction in a copy of the [final example](../../docs/design/examples/02-reviewed-result.json), leaving its ID, revision, signed-sheet claim and RELEASE decision untouched. The draft schema, local consistency checks and upstream helper all accepted that combination. A competent reviewer should catch the contradiction. The workflow still needs a reliable way to invalidate an earlier review after any relevant change.

**Consequence.** A resumed task could treat a stale decision as current. Require an exact match to a retained coverage decision before reusing approval. A matching number alone is insufficient. Separately compare the final graph with the current evidence.

### 2. High · A separate reviewer can already know the producer's answer

[Architecture, lines 60–72](../../docs/design/01-skill-architecture.md#how-much-work-does-each-case-need) asks for an omission check before exposure. [Process, lines 42–45](../../docs/design/03-operating-flow.md#how-assignments-move-through-codex) sends the candidate without first receiving that check. A default Codex fork can also inherit the answer. A separate name and a later free-text challenge cannot establish the order of events.

**Consequence.** The reviewer can repeat the collector's framing. Require an initial response before sending the candidate when claiming a blind first pass. Keep ordinary separate review distinct from blind intake. A shared workspace still requires explicit source boundaries.

### 3. High · Phase and exhaustion rules can disagree

The [decision table, lines 83–103](../../docs/design/03-operating-flow.md#decision-table) says to use the first applicable route. FORWARD can sound applicable after a graph exists, while [schema lines 47–59](../../docs/design/case.schema.json) prohibit it then. DISCOVER also consumes a return. A potential lead with one lookup left but no returns remaining is unresolved by the prose. The same ambiguity affects a rejected draft that cannot be saved as a valid snapshot.

**Consequence.** Different coordinators could loop, overspend or stop at different outcomes. Filter routes by phase and remaining allowances first. Treat a known false claim differently from a missing observation.

### 4. High · Interrupted attempts and reviewer disagreements lack a complete resolution

[Process lines 97–106](../../docs/design/03-operating-flow.md#bound-the-loop-and-preserve-corrections) call for retained reservations. Lookup outcomes in schema lines 117–125 describe completed attempts only. A crash after dispatch can leave a spent read with no recorded result. Similarly, no reviewer can sign a STOP when that reviewer never started. A coordinator needs a place to record these events outside the evidence.

A conflict between two applicable records can be faithfully reported. A dispute over whether the graph misquotes one record is a review defect to investigate. Do not ask the user to adjudicate a transcription error. If a decisive claim cannot be checked, withdraw or qualify it, or withhold approval when the defect remains.

## Disposition of the 14 preliminary concerns

| ID | Finding | Disposition |
| --- | --- | --- |
| R01 | Discovery must know the goal before looking | **Partial.** A subject and event are enough to start. The missing step is a neutral first search when the motive is unknown. |
| R02 | Evaluator misses the same unknowns | **Risk.** Independent source access helps. Completeness and improvement remain unproven. |
| R03 | Last approval has no exact predecessor binding | **Confirmed gap.** See finding 1. |
| R04 | Material metadata disappears | **Addressed in principle.** Model line 73 already requires decisive original cues in the text. Test cases where only the catalog has the date or speaker. |
| R05 | Different agent ID guarantees independence | **Insufficient assurance.** See finding 2. The architecture already acknowledges shared bias. |
| R06 | Repeated lookup of the same duty | **Observed in example.** Separate verification can be useful. Reuse the exact retained original when permitted and record the distinction. |
| R07 | Four lookups and two returns lack evidence | **Pilot parameter.** Explicitly illustrative. Test exhaustion and cost before setting defaults. |
| R08 | MUST and SHOULD are fixed | **Mostly addressed.** The promotion test in model line 34 is dynamic. Explicitly record a change when new evidence alters a fact's importance. |
| R09 | Two reviews may cost too much | **Open comparison.** The review count has no established benefit yet. |
| R10 | Source and interpretation defects are indistinguishable | **Mostly addressed.** DISCOVER and REVISE distinguish them. Clarify phase, disagreement and exhaustion. |
| R11 | JSON Schema alone is insufficient | **Expected division of responsibility.** Link and meaning checks are separate by design. Preserve the distinctions when reporting a pass. |
| R12 | Every request must take the same path | **Partially mitigated.** Direct supplied-brief interpretation and zero-lookup review exist. Criteria for selecting the least costly reviewed path need evidence. |
| R13 | Interrupted work and progress recovery | **Confirmed gap.** Use an attempt log and separate evidence binding. See finding 4. |
| R14 | No demonstrated advantage over native Codex | **Evidence gap.** No superiority claim is justified. This does not by itself invalidate the design. |

## Verification evidence

The supervisor rechecked 35 links across the overview and design files, all three original snapshots and two graphs with the [upstream helper at ae81143](https://github.com/ejacklab/ejj-intent-recovery/blob/ae81143adcc08cc6c4d2c0593c2fe85ae66f7463/src/skills/ejj-intent-recovery/run.mjs). Sixteen earlier schema violations and six consistency errors were rejected at the intended layers. Those successful controls do not cover transitions between snapshots.

### Ten additional probes

Start each probe from a fresh copy of the signed-sheet example. Change just the value shown and retain all other fields. The schema accepted all ten. The supervisor's local cross-record checks compare IDs, source catalog equality, reference membership, budget bounds, revision equality and distinct reviewer identity. The upstream helper receives only input and graph.

| Isolated change | Cross-record checks | Helper | What should detect it |
| --- | --- | --- | --- |
| Set returnsUsed to 0 | Pass | Pass | Compare with previous DISCOVER and actual dispatch |
| Empty lookups | Pass | Pass | Cumulative attempt history |
| Cancel the duty in input.context.duty | Pass | Pass | Input binding and semantic review |
| Set inspected to request only | Pass | Pass | Check coverage of decisive sources |
| Set review.revision to 1 | Reject | Pass | Revision equality |
| Set reviewer to collector | Reject | Pass | Participant check |
| Replace last need's refs with ghost | Reject | Pass | Source membership |
| Rename caseId to unrelated | Pass | Pass | Coordinator's original case identity |
| Restrict allowedSources to the current request | Pass | Pass | Source scope and authorization check |
| Remove the graph's required goal check | Pass | Reject | Upstream graph validation |

**Six passed all three mechanical checks.** These deliberate changes demonstrate the limits of snapshot validation. They are neither independent trials nor evidence of six actual incorrect model decisions. No end-to-end run of the three proposed skills occurred.

The lexical probe also reproduced the missed desk rule in T2–T4 and the success of the hand-designed role query. The [pilot](../../docs/09-pilot-study.md) compares inputs. Isolating reviewer benefit requires varying the review procedure while holding the accessible records constant.
