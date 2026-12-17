---
format_version: 1
id: ejj.context-discovery.ei-01
kind: principle
category: architecture-and-design
severity: consider
checks: []
references:
  - ejj.context-discovery.evaluator-independence-plan
  - ejj.context-discovery.ir-03
  - ejj.context-discovery.integrity-results
  - ejj.context-discovery.si-01
  - ejj.context-discovery.si-06
  - ejj.context-discovery.si-07
  - ejj.context-discovery.si-08
  - ejj.context-discovery.si-09
  - ejj.context-discovery.review-findings
  - ejj.context-discovery.review-decisions
---
# What the historical records establish

[Independence plan](../plans/evaluator-independence.md) · Wave 1 · Baseline v1 · 14 December 2026

## EI1.1 · Freeze the working versions

The [25-file manifest](../../review/independence/baseline.sha256) pins the working files by content. Local HEAD 05107a9dadb064f6b478e9c5a47df4267e685203 tracks only LICENSE. Verify from the repository root with `sha256sum -c review/independence/baseline.sha256`. All 25 matched at capture.

| Input | Version and use |
| --- | --- |
| [Minimum checklist](../requirements/03-checklist.md) | Candidate I01–I10 is primary. |
| [Integrity candidate](../integrity/README.md) | [Schema v0.2](../integrity/case.schema.json), [continuity](../integrity/06-continuity.md) and [transitions](../integrity/07-operations.md), including their Python checks. Independent semantic review remains mandatory before any question or graph, including a qualified result. |
| [Supplied-brief interface](../integrity/08-compatibility.md) | Intent Recovery ae81143adcc08cc6c4d2c0593c2fe85ae66f7463. At that checkout all three [upstream digests](../../review/integrity/baseline/upstream.sha256) matched SKILL.md, run.mjs and graph.mjs. Recheck with `sha256sum -c /absolute/path/to/review/integrity/baseline/upstream.sha256` from the upstream root. |
| [Design findings](../../review/supervisor/findings.md) and [proposals](../../review/supervisor/decisions.md) | Earlier review identified the need for a pause before disclosure. |
| [Synthetic sequence](../integrity/01-baseline.md) and [verification](../integrity/09-verification.md) | v0.1 examples, reconstructed FORWARD, synthetic receipt and test-only [v0.2 conversions](../../review/integrity/fixtures.py). Prior protocol, event log, comparison and public first assessment are pinned. Historical assignments, actual reads and isolation remain unverified. H07 and all other published cases are development material only. |

## EI1.2 · Follow two decisions

The tables show intended access and authorship. Source owners control originals. Discovery can transcribe them and edit needs. Evaluators can inspect permitted originals and candidates and write their own findings. Recovery sees only the forwarded input and writes the graph, including any question. The coordinator can inspect and retain permitted copies, control dispatch and record history. Substantive edits make any editor a contributor. The shared files do not enforce those boundaries. Anyone with workspace read or write access could see or change the corresponding copies. No independent access log establishes who did so.

### Exit signs

| Record | Read and write path | What can be established |
| --- | --- | --- |
| [Revision 1](../design/examples/01-omitted-duty.json) | Collector receives “Get the exit signs ready for tonight's show.” The brief and usher log row 8 show balcony readability. Collector leaves n3 open. Reviewer sees these three items and logs a separate lookup of show-1 checklist item 4. | The test settles adjustment only. DISCOVER targets the missing duty. The lookup is recorded separately from the three inspected IDs. Neither actual reading nor challenge timing is proven. |
| [Reconstructed revision 2](../../review/information/rev2.json) | Collector reads item 4, adds the manager's signature requirement and deadline to duty and updates n3. Reviewer lists all four passages and records FORWARD. | Three lookups and one return. Input, catalog, needs, bounds, budget and lookups match revision 3 by decoded equality. The reconstruction cannot authenticate a reviewer or actual dispatch. |
| [Revision 3](../design/examples/02-reviewed-result.json) | Interpreter adds ready and sheet. Reviewer compares the graph against all four passages and records RELEASE. | No adjustment is indicated. Give a signed sheet before doors open even if nothing changes. The synthetic receipt and reviewer label cannot authorize a live release. |

### Riverside

| Record | Read and write path | What can be established |
| --- | --- | --- |
| [Revision 2 input](../design/examples/03-open-scope.json) | Collector records “Skip Riverside in this Friday's reminder run.” The calendar row lists library and pool with no default. Handover paragraph 2 reports no tag and training data only. Collector records an unavailable register and leaves n2 open. | A faithful partial brief could go forward. The coverage reviewer, earlier decision, exact handoff and dispatch are missing. The register was not inspected. |
| Revision 2 graph and ASK | Interpreter preserves the Friday limit and uncertain live status. Reviewer lists request, calendar and handover and challenges exclusivity. “Which of this Friday's reminder runs should skip Riverside?” | Either or both remain possible. Only scope changes the exclusion. Unknown purpose alone warrants no question. No evidence binds a separate reviewer to an actual outgoing message. |
| Public H07 mutation | The earlier test reviewer saw the proposed forced choice and reference material with the key reportedly withheld. The reviewer rejected the wording after both structural arms passed it. | Excluding joint scope changes meaning. Candidate exposure rules out a blind first pass. Even an accurate assessment cannot restore the missing FORWARD. |

## EI1.3 · Risks and observable checks

| Step and risk | Evidence to check or limit to report |
| --- | --- |
| Assignment hides a writer under a new label | Match actual assignee against every selector, merger, author and repairer. Unknown history blocks approval. |
| Inherited context reveals conclusions | Record assignment settings, prior exposure and inherited messages. Uncertain exposure precludes a blind claim. |
| Shared files or progress updates reveal a candidate | Check visible paths, attachments, updates and reported reads. Fresh turns cannot prove isolation. |
| Leading instructions suggest a specific omission | Compare the actual first prompt with neutral scope and rubric. Remove hints before assignment. Preserve any earlier exposure. |
| Early disclosure or answer leakage | Require a recorded challenge before candidate disclosure. Separate keys from workers and judges until judgments are fixed. On possible leakage pause, notify the controller, preserve permitted event order, quarantine affected trials and record the deviation. Use a fresh case for any replacement. |
| Incomplete source inspection misses a separate rule | Match inspected passages, versions and permissions to material needs. Check a plausible independent lead. An ID list cannot prove comprehension. |
| Unrecorded edits after coverage or final review | Compare retained FORWARD, actual dispatch, graph and outgoing wording with reviewed copies. Reopen affected checks on change. A mutable copy alone cannot prove history. |
| Shared blind spots survive agreement | Trace obligations forward and claims backward. Test valid alternatives and compare against independently prepared expectations. Shared errors can remain. |
| Pressure to agree suppresses dissent | Withhold producer ratings, record the initial finding and preserve disputed passages and rationale through repair. Agreement alone cannot clear a defect. |
| Absence, timeout or stale replacement verdict | Reconcile attempt ID, outcome, costs and revision. Reassign if eligible and feasible. Without review record STOP in coordinator history and leave the verdict absent. |

## EI1.4 · Separate reservation

A separate author handles reservation. The controller's manifest records digests and access arrangements. Keep case details and keys outside this baseline. Confirm reservation separately before advancing.
