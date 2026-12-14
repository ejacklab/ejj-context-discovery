---
format_version: 1
id: ejj.context-discovery.evaluator-independence-plan
kind: principle
category: architecture-and-design
severity: consider
checks: []
references:
  - ejj.context-discovery.ir-03
  - ejj.context-discovery.integrity-results
  - ejj.context-discovery.si-06
  - ejj.context-discovery.si-07
  - ejj.context-discovery.si-09
  - ejj.context-discovery.skill-architecture
  - ejj.context-discovery.operating-flow
  - ejj.context-discovery.review-findings
  - ejj.context-discovery.review-decisions
  - ejj.context-discovery.pilot-study
---
# Evaluator independence · Nine-wave plan

**Proposed v0.1 · 14 December 2026 · 36 tasks · Execution pending**

**Decision to make.** What evidence lets the Codex coordinator say an independent evaluator checked the actual result against permitted originals? Does asking for possible omissions before showing the candidate help enough to justify the extra work?

The [minimum checklist](../requirements/03-checklist.md) is primary. Detailed requirements support it. [Schema and Evidence Integrity v0.2](../integrity/README.md) requires independent semantic review before sending a clarification question or releasing a graph, including a qualified result. Keep this requirement in force throughout the study. Comparisons without this review end inside the test environment.

## What counts as independent?

| Claim | Evidence to require | Limit |
| --- | --- | --- |
| Separate assignment | Coordinator records the actual assignee and every contributor across revisions. The evaluator has no part in producing the material under review. | An actor label or another invocation of a skill cannot establish this. |
| Independent semantic review | An eligible reviewer inspects permitted originals, challenges omissions, checks the proposed meaning and records a reasoned decision on the exact version. | Shared model assumptions can survive separate assignments. |
| Blind first pass | In addition, prior exposure is excluded on the available evidence and an omission challenge is received and recorded before the first candidate disclosure. | An inherited answer, uncertain exposure or missing order prevents this claim. |
| Measured benefit | Separate judges compare matched trials against independently prepared expectations. | Agreement alone cannot establish correctness or generalize beyond the cases. |

An evaluator who saw the candidate can still perform ordinary separate review if eligibility and independent inspection are established. A reviewer who wrote the proposed interpretation cannot certify it. Unknown authorship blocks approval. Unknown prior exposure blocks a claim of blindness. Keep those failures distinct.

The [design review](../../review/supervisor/findings.md) identified a missing pause between reviewer assignment and candidate disclosure. The [integrity study](../integrity/09-verification.md) found that a structurally valid question excluded a legitimate joint answer. Its reviewer saw the proposals but lacked the key. That tests judgment with answers withheld. It leaves the effect of withholding the candidate unmeasured.

## Execution order

| Wave | Lead responsibility | Prerequisite | Output to inspect |
| --- | --- | --- | --- |
| 1 | Coordinator and independent case author | Accepted candidates | Baseline, risks and reserved cases |
| 2 | Assignment reviewer | 1 | Eligibility rules and conflict examples |
| 3 | Codex coordinator | 2 | Two-stage assignment and exposure record |
| 4 | Coverage evaluator | 2 | Source inspection and omission rubric |
| 5 | Semantic evaluator | 4 | Graph and question rubric |
| 6 | Coordinator and integrity reviewer | 3, 5 | Decision history and recovery rules |
| 7 | Challenge reviewer | 6 | Paired failure and valid controls |
| 8 | Experiment coordinator and separate judges | 7 | Matched comparison and costs |
| 9 | Independent auditor | 8 | Evidence audit and recommendation |

Waves 3 and 4 can run together. Wave 5 can proceed while Wave 3 finishes. Reconcile both paths before Wave 6. The waves develop a review procedure. A single inquiry continues to use the [three skills](../design/01-skill-architecture.md) and [operating flow](../design/03-operating-flow.md). No fourth skill, infrastructure change, fixed team size or deployment is proposed.

## Wave 1 — Establish the baseline and reserve independent cases

- [ ] **EI1.1** Record exact versions of the checklist, v0.2 schema, review continuity rules, transition rules, supplied-brief interpreter and prior review evidence. Mark reconstructed examples and unverified historical assignments.
- [ ] **EI1.2** Trace one omitted signed-sheet duty and one Riverside clarification from original request through coverage and final review. Mark who could see each artifact, who could change it and where evidence of independence is missing.
- [ ] **EI1.3** List plausible failures at each step. Include inherited context, shared files, leading instructions, answer leakage, unrecorded edits, incomplete inspection, shared blind spots, reviewer absence and pressure to agree. Pair each risk with an observable check or an explicit limit.
- [ ] **EI1.4** Assign a separate author to reserve fresh synthetic case families, permitted originals, expected outcomes, acceptable alternatives and scoring keys. Keep the keys away from producers and evaluators. Record digests and actual access arrangements. Public examples including H07 are development cases only.

**Exit evidence.** A version manifest, two annotated traces, a risk register and a reservation record explain what is known, what remains unverified and how leaks will be handled.

## Wave 2 — Establish who may review

- [ ] **EI2.1** Map writes and approvals for the coordinator, Discovery workers, Recovery, evaluators and experimental judges. Include who selected, merged, edited or repaired material across all revisions. Distinguish clerical transfer from substantive authorship.
- [ ] **EI2.2** Define eligibility at both checks. Disqualify producers even if renamed or moved to another role. A reviewer may identify a defect and cite its source. Writing the replacement brief, graph or question makes that reviewer a contributor requiring reassignment.
- [ ] **EI2.3** Specify when one eligible evaluator may cover both phases or recheck a repair. Preserve earlier exposure and the original producer list. Require a new eligible reviewer when a conflict arises. Keep benchmark judges separate from operational workers and case authors.
- [ ] **EI2.4** Test a clean assignment, producer under an alias, deleted contributor, evaluator-authored fix, unchanged reviewer after producer repair and unknown assignment history. Specify how the coordinator records an unavailable reviewer without inventing a verdict.

**Exit evidence.** A role table and worked decisions distinguish eligible, disqualified and unverifiable assignments. A passed role check alone never authorizes delivery.

## Wave 3 — Control what the evaluator sees in Codex

- [ ] **EI3.1** Document the visible context in a normal inherited assignment and a fresh assignment without inherited turns. Check prompts, file names, shared workspace, progress messages, prior threads available to the worker and earlier assignments. Record what Codex cannot verify.
- [ ] **EI3.2** Draft a first message containing the original request, permitted originals or neutral locations, access limits, remaining allowances and rubric. Exclude producer conclusions, selected need rankings, self-ratings, verdicts, graph, answer key and hints about planted errors.
- [ ] **EI3.3** Require the reviewer to return a plausible omission, its consequence and a permitted check, or a reason no material lead remains. The coordinator must receive and preserve this response before sending the candidate in a second message when testing blind intake.
- [ ] **EI3.4** Exercise inherited context, an early attachment, a revealing progress update, missing or tied event order, accidental access and clean staged disclosure. Label exposure yes, no or unknown. Quarantine leaked experimental cases. For ordinary work, reassess eligibility separately and report the actual review conditions.

**Exit evidence.** Two message templates and ordered traces show exactly when disclosure occurred. A fresh Codex assignment with `fork_turns="none"` can reduce inherited context. It cannot establish workspace isolation. If exposure cannot be established, omit the blind claim.

## Wave 4 — Challenge coverage independently

- [ ] **EI4.1** Derive obligations from the original words before relying on the producer's list. Check I01, I02, I03 and I05. Apply I06–I10 when triggered. Use I04 when material. Preserve unknowns and explain why an optional detail became necessary.
- [ ] **EI4.2** Build an inspection record from authorized originals. Compare request, source IDs, versions, locator, speaker, period, exceptions, counterevidence and changed permissions. Separate inspected material from references merely listed, inaccessible sources and unsuccessful searches.
- [ ] **EI4.3** Test an omission the candidate never mentions. Follow a plausible independent lead such as a separate desk rule. Record which finding would change. Reuse exact permitted originals when possible, charge new external reads and avoid speculative searches on a complete request.
- [ ] **EI4.4** Compare the challenge with the brief. Identify the affected need and smallest corrective assignment. Select DISCOVER, FORWARD or STOP under the available allowances. Contrast an omitted binding rule with a possible lead and an honestly unresolved condition.

**Exit evidence.** A coverage rubric and paired cases show how to detect the omitted duty, forward a faithful partial brief and finish a self-contained request with zero extra reads. Request-only inspection cannot establish a duty supported elsewhere.

## Wave 5 — Verify meaning before delivery

- [ ] **EI5.1** Trace every material instruction, exception, deadline, scope alternative and independent duty from the authorized originals through the exact forwarded input into the graph. Identify where any missing item first disappeared.
- [ ] **EI5.2** Trace every claim, relationship, necessity judgment and sufficiency judgment back to support. Check direct and indirect paths, contrary evidence, no-action outcomes and explicit inferences. Challenge a plausible invented motive even when every reference resolves.
- [ ] **EI5.3** Check every proposed question for a consequential user choice, neutral wording, preserved valid combinations and at most one essential question. Contrast H07 with “Which Friday runs should be excluded?” and with a dated instruction that already settles both runs.
- [ ] **EI5.4** Test whether the final response preserves the reviewed graph, limits and question. Score any optional summary separately. Recheck changed wording that alters meaning before delivery. Keep missing measurements and reviewer disputes separate from genuine user choices.

**Exit evidence.** A two-way evidence table and annotated verdicts distinguish lost evidence, misinterpretation and legitimate uncertainty. A structural pass or a polished summary cannot settle a disputed reading.

## Wave 6 — Bind decisions and handle disagreement or interruption

- [ ] **EI6.1** Map the minimum evidence below to the existing review fields, [continuity record](../integrity/06-continuity.md) and [operations history](../integrity/07-operations.md). Identify any missing evidence before proposing a field change. Keep coordinator records outside interpreter input.
- [ ] **EI6.2** Verify the exact FORWARD, actual handoff, graph, reviewer assignment and proposed response before reuse. Reopen coverage after a material source, permission or need change. For graph-only repair retain valid coverage and require a fresh final review.
- [ ] **EI6.3** Resolve disagreements by identifying the disputed claim, original passage and criterion. Preserve real source conflicts. Route missing material to Discovery and misread supplied evidence to Recovery. Record dissent and rationale. Withhold approval for unresolved review defects. Neither a vote nor a user question settles reviewer error.
- [ ] **EI6.4** Exercise absent, timed-out and replaced reviewers, late or duplicate responses, interrupted disclosure, changed access and exhausted allowances. Reconcile each dispatched attempt once. Keep prior exposure and charges on reassignment. A coordinator failure stays outside reviewer-owned fields.

**Exit evidence.** Replay one successful review, a repaired result, a stale verdict and an interrupted review. No verdict transfers to unreviewed content. A known defect with no permitted repair results in STOP.

### Minimum evidence for each review

| Record owner | Must preserve within permission | Useful when available |
| --- | --- | --- |
| Coordinator | Case, phase, revision, actual assignment, cumulative contributors, permitted scope, exact reviewed objects and handoff | Independent confirmation of assignment |
| Coordinator | Prior exposure, known disclosure events and order, attempt outcome and remaining allowances | Context settings and elapsed time |
| Evaluator | Originals actually inspected, omission challenge, findings linked to needs and passages, contrary evidence, uncertainty and decision rationale | Alternative interpretation checked and reason dismissed |
| Coordinator and evaluator | Repair owner, affected items, applicable predecessor, fresh verdict and exact result cleared for delivery | Unchanged findings retained after recheck |

Record only permitted evidence and concise reasons. Never log private reasoning, secrets or restricted passages. If required evidence cannot be retained or checked, mark the corresponding assurance unverified. Do not expand the accepted schema during planning.

## Wave 7 — Try to defeat the review procedure

- [ ] **EI7.1** Construct paired development cases from the matrix below. Change one factor at a time, identify the first responsible check and freeze expectations before running. Include both acceptable and unacceptable variants.
- [ ] **EI7.2** Test process failures even when the answer is correct. Include hidden co-authorship, fabricated inspection, premature candidate disclosure, copied review, missing assignment and restricted material. Document which deceptions the coordinator cannot detect.
- [ ] **EI7.3** Test semantic failures even when the process appears complete. Include an omitted rule, reversed speaker, misleading date, unsupported purpose, false exclusive choice and quoted instructions presented as authority. Check for unnecessary returns and questions on valid controls.
- [ ] **EI7.4** Reconcile failures against the rubric. Keep original failures and rerun results separately. Freeze the procedure, prompts, test versions and remaining limitations before opening fresh cases. Block affected trials if a known unsafe delivery path remains.

**Exit evidence.** A reproducible matrix separates detection by code, detection by independent reading, a missed defect and an unjustified rejection. A recorded challenge without source verification cannot establish inspection.

| Development pair | Expected distinction |
| --- | --- |
| Separate reviewer versus renamed writer | Only the eligible assignee can certify. |
| Challenge before disclosure versus after it | Only the documented unexposed first pass can qualify as blind. |
| Complete request versus omitted checklist rule | Zero extra reads can be valid. A known omission needs DISCOVER or STOP. |
| Duty missing from brief versus dropped from graph | DISCOVER versus REVISE when a return remains. |
| Confirmed visibility versus training-only result | Preserve the signature in both. Only the applicable test supports readiness. |
| Neutral Friday question versus H07 | ASK may be justified. The forced choice requires repair. |
| Competing originals versus disputed transcription | Preserve the conflict. Check and correct the transcription. |
| Intact approval versus changed source under the same ID | Reuse only with matching history and current access. |
| Honest uncertainty versus known false graph at exhaustion | LIMITED may fit the first. STOP the second. |

## Wave 8 — Measure what independent review adds

- [ ] **EI8.1** Before exposing fresh inputs, register case families, planned repeats, settings, budgets, scoring criteria, minimum useful improvement, cost ceiling and treatment of missing trials. Record any unset thresholds and limit conclusions to descriptive comparisons. Keep keys withheld.
- [ ] **EI8.2** Run the matched comparisons below using synthetic records. Hold accessible evidence, user wording, interpreter version and settings constant where possible. Use separate assignments, vary trial order, prevent cross-trial hints and record actual exposure. Keep unreviewed outputs inside the experiment.
- [ ] **EI8.3** Give separate judges the authorized source set and randomized outputs without arm names, prior verdicts or expected answers. Record their judgments before opening the key. Preserve disagreements, judge exposure and unresolved cases. Score review eligibility separately from answer quality.
- [ ] **EI8.4** Report paired improvements, regressions, ties, missed defects, false alarms and failed or missing trials by family. Count calls, external reads, reread words, returns, retries and elapsed time. Record unmeasurable costs. Distinguish misses shared with the producer from errors introduced during repair.

**Exit evidence.** Publish case-level outcomes over all attempted trials, denominators per comparison and deviations. A small or contaminated sample leaves benefit uncertain. Report every unsupported release and unauthorized read individually.

### Comparison design

Follow the [review recommendations](../../review/supervisor/decisions.md) while keeping this experiment separate from the [input-selection pilot](../09-pilot-study.md).

| Comparison | What varies | What it can establish |
| --- | --- | --- |
| Same frozen flawed and valid candidates | Producer self-check, separate reviewer seeing candidate immediately, separate reviewer challenged first | Whether role separation or timing changes detection and false alarms |
| Same starting case and resources | Checklist alone, coverage review only, final review only, both reviews | Which stage prevents an error or creates needless work after repairs |
| Reference runs | Native Codex and, on short cases, all permitted records supplied | Context for cost and capability. Differences cannot be attributed solely to evaluator independence. |

Keep the previous result hidden between trials. A producer already knows its candidate, so self-check cannot count as blind. Pair a correct control with each defect to expose a reviewer who rejects everything. Report role separation, pre-disclosure timing and added review stages as distinct effects.

## Wave 9 — Audit the evidence and recommend a procedure

- [ ] **EI9.1** Assign an auditor who neither produced nor graded the tested outputs. Reconstruct the assignment, disclosure order, inspection, handoff, corrections and final decision for each critical failure and a preselected sample of successful cases across phases.
- [ ] **EI9.2** Reconcile planned, attempted, completed, failed, skipped, contaminated and unrun cases. Verify source boundaries, frozen inputs, key handling, paired counts and cost calculations. Flag any independence claim that rests solely on a name, self-report or mutable candidate.
- [ ] **EI9.3** Map every mandatory rule to a valid control, counterexample, observed result and limitation. Separate findings about procedure, semantic accuracy, timing benefit and cost. State when a second reviewer adds evidence and when its value remains unknown.
- [ ] **EI9.4** Deliver the assignment templates, review rubric, decision table, example records, regression evidence, comparison report and residual risks. Recommend acceptance as a candidate, revision or further study. Reserve adoption for the owner.

**Proposed exit criteria.** Every required rule has inspectable evidence or an explicit gap. Withhold a positive recommendation for any unresolved unsafe approval, unauthorized disclosure, unsupported independence claim or unexplained rejection of a valid control. Recommend mandatory blind intake only if its benefit and cost meet preregistered criteria. Independent semantic review remains mandatory regardless of that result.

## Monitoring during later execution

Use `EI1` through `EI9` for waves and the 36 task IDs above for individual reports. Record start, task outcome, blocker, retry, reassignment and wave completion as they occur. Each report includes UTC time, task, responsible role, artifact version, check performed, finding, limitation and next eligible work. Keep live messages to unexposed reviewers free of case answers.

The coordinator checks each exit condition before starting dependent work. Escalate possible false approval, exposure of a reserved answer or unauthorized access immediately. Pause the affected path, preserve permitted evidence and document the remedy. Never count missing work as a pass. End at the Wave 9 recommendation.
