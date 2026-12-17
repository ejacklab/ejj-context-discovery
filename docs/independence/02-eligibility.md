---
format_version: 1
id: ejj.context-discovery.ei-02
kind: principle
category: architecture-and-design
severity: consider
checks: []
references:
  - ejj.context-discovery.evaluator-independence-plan
  - ejj.context-discovery.skill-architecture
  - ejj.context-discovery.operating-flow
  - ejj.context-discovery.si-06
  - ejj.context-discovery.si-07
---
# Who may review this revision?

**Wave 2 · Candidate v0.1** · [Plan](../plans/evaluator-independence.md) · [Architecture](../design/01-skill-architecture.md) · [Operating flow](../design/03-operating-flow.md)

## EI2.1 · Record who made each decision

| Assignment | What the assignee writes or controls | Authority |
| --- | --- | --- |
| Coordinator | Access, allowances, assignments, version history, dispatch and delivery. Record any additional production work under the same identity. | Checks eligibility and enforces decisions. Cannot supply the independent verdict. |
| Discovery workers | Select sources and passages, rank needs, merge accounts, write and repair the brief. Include each contributing worker and editor. | May propose a brief. Cannot approve either check. |
| Intent Recovery | Interprets the forwarded input, writes and repairs the graph and question. | May propose a result. Cannot approve either check. |
| Evaluator | Records inspection, challenge, findings, requested correction and reasoned decision for the exact candidate. | May authorize interpretation at coverage and delivery at final review, subject to all other checks. |
| Case author | Prepares experimental originals, alternatives and scoring key. | Sets expectations. Cannot work or judge the trial. |
| Experimental judge | Independently scores randomized outputs against authorized sources. | Can grade a trial only. Cannot approve delivery. |

Copying a fixed packet intact or attaching an unchanged graph to its exact input is clerical. Choosing between passages, reconciling duplicates by meaning, editing a deadline or drafting the response is production, even if the coordinator does it. Keep a record of the assignee, action and affected version so the distinction can be checked.

## EI2.2 · Check the actual assignment twice

Before coverage and again before final review, match the actual assignee to the coordinator's retained dispatch and returned work. Reconcile aliases and the snapshot's `producers` with all contributors through that revision, including earlier drafts, repairs and superseded material. Check again before relying on the verdict. Keep this history outside interpreter input.

- **Disqualified** if the reviewer contributed anywhere in that history. Renaming a worker or invoking another skill changes nothing. As an additional safeguard, assign review separately from the acting coordinator even when all transfers were clerical.
- **Unverifiable** if identity, history or a missing contributor cannot be reconciled. Withhold approval until resolved. A new reviewer alone cannot restore missing production history.
- **Eligible** if the separate assignment is established and the full history rules out a conflict. Verify access, independent inspection and the exact result separately. Eligibility alone authorizes neither forwarding nor delivery.

A reviewer may cite a passage and identify the defect, for example “The question excludes a joint selection allowed by the request.” Supplying replacement wording or writing the corrected brief or graph makes that reviewer a producer. Preserve the change and assign another eligible reviewer.

## EI2.3 · Recheck conflicts and exposure separately

The same eligible evaluator may cover both phases or recheck a producer's repair. Preserve earlier assignments, contributors and exposure by reviewer and version. Require a fresh decision on changed work. Reopen coverage for changed evidence, permissions or needs. A graph-only repair can retain [verified coverage](../integrity/06-continuity.md). On conflict, replace the reviewer and repeat affected reviews.

Record prior exposure as yes, no or unknown. Yes or unknown still permits ordinary review if all other checks pass. Claim a blind first pass only with supported absence of prior exposure and trusted order showing receipt of the challenge strictly before first disclosure. A recheck cannot erase earlier sight of the candidate.

Keep judges separate from the case authors, coordinator, producers, operational evaluators and one another. Check actual assignments and exposure. Withhold arm names, prior verdicts, other scores and keys until independent judgments are recorded. Preserve disagreements. Flag a leak and quarantine the affected trial.

## EI2.4 · Worked assignment checks

Synthetic walkthrough. C coordinates, D writes the brief, R writes the graph and E reviews. Each row varies the clean assignment independently.

| Evidence checked | Decision and consequence |
| --- | --- |
| Dispatch confirms distinct assignments. C transferred the exact packet. History shows D at coverage and D plus R at final. | E is eligible at both checks. Two decisions are required. |
| Dispatch ties “E” to D. | Disqualified at both checks. Replace the reviewer. |
| Final snapshot lists only R. Earlier receipt identifies D. | Block reuse. Reconcile the missing contributor and restore D. D remains disqualified. |
| E wrote the replacement question and R copied it. | Add E as a contributor. Use another eligible reviewer for the repaired result. |
| E cited the defect. R independently repaired the question. | E remains eligible for fresh final review. Record prior exposure as yes. |
| Candidate names E but the original assignment history is lost. | Unverifiable. Withhold approval even if the names differ. |
| C selected the winning interpretation. | Add C to producers. C cannot certify it. |
| A judge also wrote the scoring key. | Reject the assignment. Obtain an independent judgment before opening the key. |
| E timed out and no eligible replacement is available. | Coordinator stops delivery. Leave the current review absent. |

For the timeout, record case, phase, revision, attempt, assignee, dispatch status, reason and remaining allowances in [coordinator history](../integrity/07-operations.md). Preserve previous decisions separately. Report incomplete review without fabricating an evaluator's STOP. These checks assume trustworthy assignment evidence. A producer comparison alone cannot detect concealed collaboration or prove independent reading.
