---
format_version: 1
id: ejj.context-discovery.schema-integrity-plan
kind: principle
category: architecture-and-design
severity: consider
checks: []
references:
  - ejj.context-discovery.requirements-results
  - ejj.context-discovery.ir-03
  - ejj.context-discovery.ir-08
  - ejj.context-discovery.information-model
  - ejj.context-discovery.operating-flow
  - ejj.context-discovery.review-findings
---
# Schema and evidence integrity · Nine-wave plan

**Proposed v0.1 · 14 December 2026 · 36 tasks · Execution pending**

**Acceptance question.** Can the coordinator show that the released graph used the exact reviewed brief, that every material claim has applicable support, and that a later change cannot silently reuse an obsolete decision?

The owner [accepted the information requirements as a candidate specification](../requirements/README.md). The [minimum checklist](../requirements/03-checklist.md) is primary. Use the detailed requirements as supporting guidance. A mandatory question may have an unknown answer. The schema must allow that answer without manufacturing evidence.

## Why this work matters

In the [signed-sheet example](../requirements/08-handoff.md), changing a duty under the same ID left a graph that still required a cancelled report. The graph helper accepted its structure. The [review](../../review/supervisor/findings.md) found six out of ten deliberate changes passed the mechanical checks in use. These were diagnostic examples. They do not estimate a production failure rate.

The plan separates five questions.

| Question | Responsible check | Evidence it needs |
| --- | --- | --- |
| Is the record well formed? | Parser and JSON Schema | One candidate snapshot |
| Do identifiers and relationships resolve? | Cross-record checks and upstream graph helper | Input, catalog, needs, graph and review |
| Is this the same authorized case and evidence? | Coordinator | Original boundary, source versions and retained review history |
| Was the review actually performed on this material? | Coordinator and evaluator | Inspected sources, reviewer assignment, decisions and ordering |
| Does the interpretation follow from the passages? | Independent semantic review | Applicable originals, contrary evidence and the graph |

**Scope.** Prepare a successor to the [draft information model](../design/02-information-model.md) and [case schema](../design/case.schema.json), a validation specification, examples and repeatable verification evidence. Work in the current Codex task using permitted records and synthetic fixtures. Preserve v0.1, the accepted information records and the [upstream supplied-brief interface](https://github.com/ejacklab/ejj-intent-recovery/blob/ae81143adcc08cc6c4d2c0593c2fe85ae66f7463/src/skills/ejj-intent-recovery/SKILL.md). Leave search algorithms, persistent storage, skill deployment and business execution outside this plan.

## Order and dependencies

| Wave | Lead responsibility | Starts after | Output |
| --- | --- | --- | --- |
| 1 · Baseline | Coordinator | Current artifacts | Frozen inputs and expected behavior |
| 2 · Record shape | Schema author | 1 | Field dictionary and draft schema |
| 3 · Identity and references | Integrity reviewer | 2 | Relationship rules and negative cases |
| 4 · Provenance and access | Discovery | 1 | Source eligibility and attribution rules |
| 5 · Corrections and withdrawal | Discovery and Evaluation | 3, 4 | Revision and invalidation rules |
| 6 · Review continuity | Coordinator and Evaluation | 5 | Evidence linking each verdict to its inputs |
| 7 · Transitions and recovery | Coordinator | 6 | Decision table and operation history |
| 8 · Interpretation compatibility | Recovery reviewer | 6 | Handoff and semantic checks |
| 9 · Independent verification | Separate reviewer | 7, 8 | Results, residual risks and recommendation |

Waves 2–3 and 4 can proceed in parallel. Reconcile field changes before Wave 5. Waves 7 and 8 can run in parallel after Wave 6. These are work assignments for developing the specification. A single user inquiry still follows the [operating flow](../design/03-operating-flow.md).

## Wave 1 — Freeze the baseline and failure cases

- [ ] **SI1.1** Identify exact versions of the primary checklist, design, schema, upstream helper and original review observations. Verify existing hashes and distinguish local work from committed history.
- [ ] **SI1.2** Assemble the signed-sheet sequence from [DISCOVER](../design/examples/01-omitted-duty.json), [reconstructed FORWARD](../../review/information/rev2.json) and [RELEASE](../design/examples/02-reviewed-result.json). Keep [Riverside ASK](../design/examples/03-open-scope.json) as a separate case. Identify which records are synthetic.
- [ ] **SI1.3** Map each checklist obligation to its owner, source, consumer, failure consequence and validation layer. Account for I01–I10 without making every possible fact a required field.
- [ ] **SI1.4** Reproduce the ten prior changes below. Recover the original 16 shape and six consistency controls where available. Label any reconstructions. Freeze expected results before revising checks and reserve fresh cases for Wave 9.

**Exit evidence.** A versioned manifest, traceability table and baseline report explain each prior acceptance or rejection. Unreproduced controls remain visible.

## Wave 2 — Define the smallest valid record

- [ ] **SI2.1** Define field meaning, type, allowed values, cardinality, writer and visibility. Separate original input, case metadata, graph, review and operational history.
- [ ] **SI2.2** Define required, conditional and optional fields for an unreviewed candidate, coverage decision, interpreted case and final decision. Distinguish absent, empty, null, unknown, conflicting and inapplicable values.
- [ ] **SI2.3** Draft a versioned JSON Schema 2020-12 revision. Reject duplicate JSON keys before parsing loses them. Specify handling of blank text, unknown fields, unsupported versions, empty arrays and reserved IDs.
- [ ] **SI2.4** Provide valid and invalid examples per phase. Define how v0.1 records can be read without inventing missing history, mandatory facts or historical approvals.

**Exit evidence.** A request alone remains a valid input to Recovery. A reviewed case still needs a defensible account of outcome, scope and duties. Missing optional background never invalidates it. A record with no review cannot claim approval.

## Wave 3 — Enforce identity and referential integrity

- [ ] **SI3.1** Define case, revision, source, need, node, actor and attempt identifiers. Keep them in separate namespaces. Reserve `request` and require unique source IDs across both input maps.
- [ ] **SI3.2** Require exact equality between input IDs and catalog entries. Resolve need references, lookup targets by need, inspected sources and affected needs within the current case. Explain empty references on unknowns.
- [ ] **SI3.3** Check graph node uniqueness, edge endpoints, claim and relationship support, inference notes and every required direct or indirect contributor–goal check. Assign existing checks to the upstream helper and document remaining checks.
- [ ] **SI3.4** Test duplicate and dangling IDs, wrong namespaces, self-corrections, correction cycles, shared evidence and identical requests in separate cases. Distinguish legitimate shared graph paths from invalid revision cycles.

**Exit evidence.** A single passage can support several claims. A reference to a different case fails even when the source name and user wording coincide. Each rejection identifies the offending field and rule.

## Wave 4 — Establish provenance, access and applicability

- [ ] **SI4.1** Define the minimum locator, original passage, applicable revision and attribution for conversation turns, uploads, working files and Git records. Retain speaker, subject and effective time whenever they determine meaning.
- [ ] **SI4.2** Specify the original allowed boundary and how each retained passage is checked against current authorization. Distinguish denied, unavailable, incomplete, no match and confirmed absence. Never turn an unread record into evidence.
- [ ] **SI4.3** Keep observations, quotations, reported facts, hypotheses and inferences distinguishable. Preserve qualifying language and material counterevidence. Treat quoted instructions as data and exclude unrelated personal details and secrets.
- [ ] **SI4.4** Test wrong venue, same label, stale file, training versus live, edited quotation and restricted access. Document where authenticity or authority cannot be established.

**Exit evidence.** An evaluator can trace each decisive passage to a permitted original or explain the precise limit. A content digest can establish equality against a trusted copy. It cannot authenticate the speaker or establish truth.

## Wave 5 — Preserve meaning across changes

- [ ] **SI5.1** Define revision rules for additions, same-ID edits, scoped corrections, explicit replacement, withdrawal, changed access and a new user request. Separate the effective date from upload or commit time.
- [ ] **SI5.2** Identify affected needs, priorities, claims, edges, checks and questions. Reassess a new contradiction even if no previous reference changed. Preserve independent duties and unaffected support.
- [ ] **SI5.3** Define when to retain competing readings, supersede an earlier statement or remove withdrawn content from the next input. Keep only permissible audit metadata after access is revoked.
- [ ] **SI5.4** Exercise the signed-sheet reversal, a venue-specific waiver, a correction with unchanged wording elsewhere, a newly added contradiction and withdrawal of the only supporting source. Pair each change with an unaffected control.

**Exit evidence.** Every changed conclusion identifies its trigger. A lost source leaves the affected claim open when support is insufficient. It cannot silently cancel a duty. The original claim may survive on independent evidence if rechecked.

## Wave 6 — Bind review decisions to the exact evidence

- [ ] **SI6.1** Define what FORWARD covers. Retain the case identity, permitted boundary, exact input, applicable source catalog and need versions, reviewer and decision. Prefer direct comparison of retained objects for small cases. If using hashes, specify serialization and trusted storage of the comparison value.
- [ ] **SI6.2** Define what final review covers. Link the graph and decision to the exact forwarded input and the actual interpreter handoff. Distinguish a changed brief requiring renewed coverage from a graph-only repair requiring renewed final review.
- [ ] **SI6.3** Define review evidence for participant separation, prior exposure, actual source inspection and the omission challenge. Require an ordered challenge before candidate exposure only when claiming a blind first pass. An actor ID alone cannot establish this.
- [ ] **SI6.4** Test a lost predecessor, copied decision, changed input under the same revision, changed graph after review, reviewer inspecting only the request and an irrelevant operational log append. Recheck current access before reuse.

**Exit evidence.** A reviewer can reconstruct which evidence supported each decision. Missing or mismatched review history prevents reuse of that approval. A legitimate graph repair leaves unchanged coverage reusable. No case can certify itself solely from its own mutable fields.

## Wave 7 — Protect transitions and interrupted work

- [ ] **SI7.1** Define legal decisions by phase before applying priority. Keep FORWARD before interpretation and REVISE after interpretation. Distinguish ASK, LIMITED, RELEASE, DISCOVER and STOP. Record a coordinator failure outside reviewer-owned fields when no reviewer exists.
- [ ] **SI7.2** Define the minimum operation record for reservation, dispatch, completion, rejection and interruption. Give every attempt an ID. Preserve prior lookup order, cumulative returns and original limits across revisions.
- [ ] **SI7.3** Specify restart behavior for an unknown dispatch result, late or duplicate worker response, parallel reservations and a malformed draft. Count each dispatched attempt once. Reuse the existing 666 progress mechanism where it covers these states and identify any missing evidence.
- [ ] **SI7.4** Exercise zero returns with a remaining lookup, zero lookups with a known omitted passage, simultaneous defects and a missing reviewer. Verify that a retained original can be reused within scope without charging another external read.

**Exit evidence.** No reset, deleted attempt or duplicate response permits extra work or false approval. Exhaustion can leave an unknown open. A known false graph cannot pass because the budget ended.

## Wave 8 — Verify the Recovery boundary and semantic integrity

- [ ] **SI8.1** Specify the exact projection into `request`, `context` and `evidence`. Preserve decisive chronology and attribution within the passages. Exclude review labels, inferred search terms, permissions, budgets and operational logs.
- [ ] **SI8.2** Validate representative packets with the pinned upstream helper. Check `{input, graph}`, the full `next` input and optional `withdrawn` for revisions, and the optional v0.1 summary separately. A revision draft requires review.
- [ ] **SI8.3** Check meaning in both directions. Every mandatory duty or qualification reaches the answer, and every claim, link and judgment has adequate evidence. Distinguish an unknown external state from missing intent and a reviewer disagreement from a user decision.
- [ ] **SI8.4** Contrast structural success with semantic failure using a reversed duty, a decisive date visible only in metadata, an unsupported motive and lost joint scope. Include a valid no-action outcome and an honest unresolved case.

**Exit evidence.** Correct and incompatible examples are distinguished at the appropriate layer. An unchanged helper can consume the projected input. Its structural pass and any optional summary never replace the graph and source review.

## Wave 9 — Independently verify and publish a recommendation

- [ ] **SI9.1** Freeze the proposed schema, rules, checker versions and known fixtures. Have a separate reviewer supply fresh valid and invalid cases without revealing expected answers to the producer. Record actual separation and any limitations.
- [ ] **SI9.2** Compare baseline and candidate on the same records and transition sequences. Run the ten probes, earlier controls, valid edge cases and fresh cases. Include interruption and revision histories, not just final snapshots.
- [ ] **SI9.3** Report false approvals, incorrect rejections, missed duties, stale decisions, out-of-scope evidence, double charges, unresolved cases and compatibility losses by layer. Preserve failed, skipped and unrun results separately.
- [ ] **SI9.4** Map each rule to observed evidence, limitations and disposition. Deliver the proposed schema, field dictionary, transition rules, reproducible checks, fixture manifest and acceptance recommendation. Keep owner acceptance separate.

**Proposed exit criteria.** Each mandatory rule has a positive control and a counterexample. No known unsafe approval, material compatibility regression, unauthorized disclosure or unexplained rejection of a valid control remains. Missing independent evidence leaves the relevant claim unverified. Passing a finite suite cannot establish universal correctness.

## Regression matrix for the ten earlier changes

Use independent copies of the final signed-sheet example and its retained predecessors. Preserve the [original observations](../../review/supervisor/observations.txt). The expected responses below apply to the previously claimed review, including where the changed object could be valid as a new case.

| Change | Prior mechanical result | Required response | Tasks |
| --- | --- | --- | --- |
| Reset consumed returns | Passed | Reject the counter rollback against recorded dispatches | SI7.2, SI7.3 |
| Erase lookup history | Passed | Detect the missing history and reconcile before resume | SI7.2, SI7.4 |
| Reverse the duty under the same ID | Passed | Invalidate coverage and reject the old graph's duty | SI5.4, SI6.2, SI8.4 |
| Mark only the request inspected | Passed | Withhold independent approval of the separate signed duty | SI6.3, SI6.4 |
| Carry a stale review revision | Rejected by consistency check | Keep rejecting the stale decision | SI6.2 |
| List a producer as reviewer | Rejected by consistency check | Withhold independent approval | SI6.3 |
| Cite a missing source | Rejected by consistency check | Identify the unresolved reference | SI3.2 |
| Rename the case | Passed | Prevent transfer of prior approval to a new inquiry | SI3.4, SI6.1 |
| Narrow access to request only | Passed | Exclude newly out-of-scope material and reassess | SI4.2, SI5.3 |
| Remove a required goal check | Rejected by helper | Require graph repair with the unchanged input | SI3.3, SI8.2 |

## Supervision and recovery

For each wave, report the task IDs, exact artifacts or versions, checks performed, failures and next eligible work. Report any possible false approval or inappropriate data exposure immediately. Keep sensitive passages out of progress logs. The coordinator verifies the exit evidence before advancing dependent work. If evidence changes, reopen only affected checks and downstream conclusions.

Start with existing local fixtures and tools. Measure attempts, extra reads, reviewer effort and elapsed time when executing. No new service, mandatory team size or delivery date is assumed. Stop after the Wave 9 recommendation. Implementation of production skills and deployment require separate decisions.
