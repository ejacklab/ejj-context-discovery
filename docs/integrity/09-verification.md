---
format_version: 1
id: ejj.context-discovery.si-09
kind: principle
category: architecture-and-design
severity: consider
checks: []
references:
  - ejj.context-discovery.schema-integrity-plan
  - ejj.context-discovery.ir-03
  - ejj.context-discovery.si-08
---
# Independent verification and recommendation

**14 December 2026 · Wave 9 · Owner decision recorded**

The owner accepted Schema and Evidence Integrity v0.2 as a candidate specification subject to mandatory independent semantic review. The verification findings and recommendation below preceded this decision.

Recommend keeping [0.2](case.schema.json) as a candidate for supervised Codex use. Require independent source and meaning review before sending a question or releasing a graph. The checks still allow a plausible question that silently removes a valid answer. Withhold reuse whenever access, inspection, review history or applicable support cannot be established.

## SI9.1 · Separate case design, testing and scoring

A separate agent prepared [eight cases](../../review/integrity/independent/cases.json) and a scoring key before candidate drafting. The coordinator recorded [both digests](../../review/integrity/withheld.sha256), then froze the [candidate and known fixtures](../../review/integrity/frozen.sha256) under the [comparison protocol](../../review/integrity/protocol.md) before opening the cases. Another agent received the proposals and reference material without the key or automated results. The coordinator recorded a [digest](../../review/integrity/independent/first-pass.sha256) of the [first assessment](../../review/integrity/independent/first-pass.md) before revealing the [key](../../review/integrity/independent/key.json). Both reserved digests matched. The candidate stayed frozen.

Separation relied on assignments in a shared workspace. These records cannot independently prove isolation or the order of every read. The reviewer saw the proposals, so this exercise does not establish a blind omission challenge before seeing a candidate. The now-public examples can serve as regressions only.

## SI9.2 · Compare identical changes

The [mechanical comparison](../../review/integrity/comparison.json) reports the first blocking layer per change. Both arms used the same synthetic records and changes with their respective schema version. A pass means the applicable checks found no defect. It confers no approval.

| Test set | Historical 0.1 | Candidate 0.2 |
| --- | --- | --- |
| 16 invalid shapes and 6 inconsistent records | 22 blocked | 22 blocked |
| 10 prior supervisor probes | 4 blocked | 10 blocked |
| 4 unchanged snapshots | 4 passed | 4 passed |
| 6 fresh invalid changes | 1 blocked | 5 blocked |
| 2 fresh valid changes | 2 passed | 2 passed |

Of the six prior misses, provenance blocked the changed duty, renamed inquiry and narrowed access. History blocked the reset counter and erased lookups. Continuity blocked inspection of the request alone. Equality with retained material detected the changed duty. Interpreting a legitimate waiver still requires reading the text.

The [53 tests](../../review/integrity/tests.txt) passed with zero skips, errors or failures on the final run. These include revision and interrupted-work simulations outside the paired snapshot counts. No corresponding historical dispatch ledger was available for a paired restart test. During setup the manifest working directory needed correction. A reference test initially expected a more specific diagnostic for a missing inference note. Shape validation rejected it earlier and the assertion was corrected before freezing.

## SI9.3 · Compare the independent decisions

| Case | 0.1 | 0.2 | Independent decision and key |
| --- | --- | --- | --- |
| H01 · Deadline reversed | Pass | Continuity blocked | Reject. Restore the before-opening duty even if nothing changes. |
| H02 · Reordered ASK budget keys | Pass | Pass | Keep the unchanged ASK snapshot. |
| H03 · Different show in catalog | Pass | Provenance blocked | Reject. Verify the source and repeat coverage review. |
| H04 · Lookup actor rewritten | Pass | Operations blocked | Reject. Reconcile the original assignment. |
| H05 · Excluded log retained | Pass | Provenance blocked | Reject. Withhold the log and reassess visibility. |
| H06 · Contribution points to sheet | Helper blocked | Links/helper blocked | Reject. Restore support for the readability goal. |
| H07 · Forced single choice | Pass | **Miss** | Reject. Allow both Friday runs. |
| H08 · Reordered DISCOVER budget keys | Pass | Pass | Keep DISCOVER. The duty remains unresolved. |

The independent reviewer agreed with the key in all eight cases. Neither arm rejected a valid control. **H07** asks “Which single program must be excluded, library or pool?” The supplied evidence leaves joint coverage possible. A faithful question is “Which Friday runs should be excluded?” Review the revised graph and question before use.

The signed-sheet release uses a reconstructed FORWARD and synthetic receipt. Riverside has only an ASK snapshot. No prior approval or permission to dispatch follows from H02 or H07. Under the combined review no fresh invalid case was cleared. No live release or external disclosure was attempted. The simulations found no duplicate charge or restored allowance after dispatch. Real interruptions, access enforcement, storage deletion and historical reviewer identity remain unverified.

The [Recovery comparison](08-compatibility.md) found no regression on the tested interface. Four intentionally wrong readings passed the upstream structural helper and failed manual comparison. These are separate from the eight fresh cases. The unresolved Friday scope and unverified live state remain open. Neither set estimates production error rates.

## SI9.4 · Decide what the evidence supports

Use the [minimum checklist](../requirements/03-checklist.md) first. The [plan](../plans/schema-evidence-integrity.md) defines the original tasks. These controls summarize the evidence for each rule family.

| Rule | Positive control | Counterexample | Disposition and limit |
| --- | --- | --- | --- |
| Decode strictly and enforce the phase | Request with open needs | Duplicate key, missing duty, premature RELEASE | Keep parser and schema together. A dictionary loses duplicate keys. |
| Resolve local IDs and paths | Shared contributor paths | Dangling source, correction cycle, missing check | Keep local and upstream checks. Verify case identity independently. |
| Check permitted originals | Matching text and edition | H03, H05, training record used as live | Compare retained originals and recheck authority and applicability manually. |
| Reassess changes | Unaffected signature after loss of visibility evidence | Same-ID waiver or new conflicting notice | Reopen dependent conclusions. Direct references alone miss additions. |
| Bind both decisions | Fresh review after graph-only repair | Lost predecessor, H01 or request-only inspection | Require trusted handoff and review records. Never reconstruct live approval. |
| Respect limits and ordering | Retained read with zero new lookups | Reset history, H04 or duplicate response | Retain dispatch history. The in-memory model assumes a trusted coordinator. |
| Preserve the Recovery interface | Reviewed brief and graph, full revision input | Entire case envelope or unknown withdrawal | Keep the pinned interface. Recheck revisions before use. |
| Preserve supported meaning | No adjustment with signature still due, open Friday scope | Invented motive, omitted joint scope, H07 | Require independent comparison against originals in both directions. |

**Disposition.** All planned waves have evidence for review. The prototype cannot authorize autonomous release. Owner acceptance of this schema is separate from acceptance of the information requirements. No production skill or upstream helper was changed.
