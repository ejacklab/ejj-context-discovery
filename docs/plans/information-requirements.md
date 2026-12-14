---
format_version: 1
id: ejj.context-discovery.information-requirements-plan
kind: principle
category: architecture-and-design
severity: consider
checks: []
references:
  - ejj.context-discovery.information-model
  - ejj.context-discovery.operating-flow
  - ejj.context-discovery.material-gaps
  - ejj.context-discovery.review-findings
  - ejj.context-discovery.evidence-handoff
  - ejj.context-discovery.pilot-study
---
# Information requirements for Codex · Nine-wave plan

**Proposed v0.1 · 14 December 2026 · 36 tasks · Execution pending**

**Decision to make** — What is the least information Codex must account for so EJJ Intent Recovery can recover the user's practical goal, preserve explicit obligations and say precisely what remains unknown?

The planned deliverable is a reviewed information checklist, rules for changing priorities, a mapping from evidence to the supplied brief and a set of cases showing where collection should stop. Use these nine waves to develop that specification once. The [six operating waves](../design/03-operating-flow.md) describe how the proposed skills would later handle an individual request.

## Boundaries and responsibilities

- **Baseline.** Use the [information model](../design/02-information-model.md), [review findings](../../review/supervisor/findings.md) and [Intent Recovery contract at ae81143](https://github.com/ejacklab/ejj-intent-recovery/blob/ae81143adcc08cc6c4d2c0593c2fe85ae66f7463/src/skills/ejj-intent-recovery/SKILL.md). Treat the local design as a draft. Keep the upstream interface unchanged.
- **Scope.** Specify what must be known, what should be sought when useful, how to express limits and how to demonstrate that the brief carries the right information. Defer new skills, search infrastructure, runtime routing, storage, retry budgets and schema implementation.
- **Ownership.** The coordinator maintains one checklist. Discovery owns evidence identification. Evaluation challenges omissions. The Recovery reviewer checks compatibility against the existing skill. These are responsibilities. No particular number of agents is required.
- **Effort.** Start with task-visible information, the project records and small synthetic examples. No new service or paid data source is assumed. Reuse a passage across questions by ID. Record additional reads, repeated questions and irrelevant records during later trials. No deadline has been set. Completion depends on the evidence in Wave 9.

## Strategy at a glance

| Wave | Question | Depends on | Output |
| --- | --- | --- | --- |
| 1 | What must the interpreter be able to say? | Existing contract | Consumer requirements |
| 2 | Which facts could change that answer? | 1 | Information inventory |
| 3 | Which questions must every case address? | 2 | Minimum checklist |
| 4 | When does optional information become essential? | 3 | Priority rules |
| 5 | What makes evidence applicable and usable? | 2 | Evidence rules |
| 6 | How do we find omissions without guessing motives? | 4, 5 | Omission checks |
| 7 | What do we do when evidence runs out? | 6 | Sufficiency and clarification table |
| 8 | Can the information survive the handoff? | 7 | Traced example briefs |
| 9 | What evidence justifies accepting the requirements? | 8 | Verification report and disposition |

Wave 5 can proceed alongside Waves 3–4 after the inventory exists. Join their results before Wave 6. If a check fails, reopen the affected requirement and its dependent examples. Preserve unrelated findings.

## Wave 1 — Establish the consumer's requirements

**Lead · Recovery reviewer.** Start from the answer the user needs. Avoid building a list of everything a tool can read.

- [ ] **W1.1** Identify accepted starting inputs, including a direct request, a brief plus action prompt, a complaint, an observation and a correction. Define the response to an empty input.
- [ ] **W1.2** Map the requested activity, intermediate means, valued outcome, affected people, reason, limits and success conditions to the existing graph roles.
- [ ] **W1.3** Identify the support needed for each relationship and for the two comparisons. What remains unmet without intervention? What could still fail after perfect completion?
- [ ] **W1.4** Separate intent evidence from execution inputs, solution preferences inferred by an agent and permission to act. Preserve any explicitly required method.

**Exit check.** Each requested information category maps to an observable difference in the answer or to a required evidence safeguard. An observation alone never becomes an invented task.

## Wave 2 — Inventory the information

**Lead · Discovery.** Give each distinct need a stable identifier. The following is the proposed starting inventory to challenge.

| ID | Information family | Examples |
| --- | --- | --- |
| I01 | Original expression | Exact wording, supplied history, speaker, correction or hypothetical |
| I02 | Subject and scope | Actor, beneficiary, event, object, location, period, recurrence, exclusions |
| I03 | Practical outcome | Valued result, observable success, threshold, multiple compatible objectives |
| I04 | Reason and history | Consequence, triggering problem, prior attempt, failure, workaround |
| I05 | Binding duties | Method, separate deliverable, deadline, exception, cancellation, privacy rule |
| I06 | Present conditions | Current state, failed or successful check, execution uncertainty, limits on effectiveness |
| I07 | Relationships | Shared means, parts of success, dependency, incompatibility, counterexample |
| I08 | Source support | Exact passage, source ID, locator, version, authority, effective period |
| I09 | Changes and disputes | Later decision, correction, withdrawal, conflicting accounts, affected scope |
| I10 | Uncertainty and access | Missing meaning, external unknown, unavailable source, evidence boundary, essential choice |

- [ ] **W2.1** Decompose each family into answerable questions. Record the decision each answer could change.
- [ ] **W2.2** Map each question to permitted source types available in Codex, such as the current conversation, named uploads, working files and applicable Git records. Mark uncertain access explicitly.
- [ ] **W2.3** Distinguish a claim, the source that supports it and an agent inference. Record the basis for an inference and competing support where applicable.
- [ ] **W2.4** Merge duplicate questions and link shared evidence by ID. Keep requests with identical wording in separate cases when their underlying records differ.

**Exit check.** Every inventory entry has a purpose, an example and a possible source or an explicit access limit. Remove any entry with no effect on interpretation or evidence integrity.

## Wave 3 — Define the minimum checklist

**Lead · Discovery with Evaluation.** Classify individual questions, not whole documents. A single useful document can contain irrelevant material.

- [ ] **W3.1** Specify the only required starting content, a usable original utterance. Preserve its words and any applicable supplied context. Do not require a questionnaire.
- [ ] **W3.2** Require an account of outcome, scope and binding duties in every case. Allow `supported`, `open`, `conflict` or `na` with a reason. “No duty stated in the reviewed material” is a bounded finding.
- [ ] **W3.3** Define conditional obligations. Require attributable support for retained claims, applicable corrections and counterevidence, and any material qualification of success. Keep external conditions distinct from intent gaps.
- [ ] **W3.4** Classify useful background, aliases, earlier attempts and incidental observations as SHOULD when they cannot change the answer. Define which unrelated, private or execution-only details to exclude.

**Exit check.** A complete one-sentence request can finish with zero extra lookups. Missing mandatory evidence leaves the affected claim open. A SHOULD item alone never compels collection or clarification.

## Wave 4 — Specify priority changes

**Lead · Evaluation.** Apply the [materiality test](../06-material-gaps.md) to the same actor, event and period.

- [ ] **W4.1** For each disputed need, vary one plausible fact at a time. Identify any change to the practical goal, covered population, duty, essential qualification or applicable authority.
- [ ] **W4.2** Define promotion from SHOULD to MUST when new evidence makes that distinction material. Record the trigger, prior priority, new priority, source IDs and affected claim.
- [ ] **W4.3** Define reassessment when a correction removes the dependency. Preserve the prior basis, current uncertainty and independent obligations. Inaccessibility alone never lowers priority.
- [ ] **W4.4** Pair a positive example with a negative control. A past printing failure can reveal a privacy duty. An unrelated training-screen observation cannot establish a live setting.

**Exit check.** Two reviewers can identify the same changed requirement from the cited facts, or record precisely why they disagree. A new label without a decision consequence fails the check.

## Wave 5 — Define acceptable evidence

**Lead · Discovery with Recovery reviewer.** Establish what the interpreter must actually see.

- [ ] **W5.1** Specify traceability for each retained passage. Preserve source identity and wording, plus speaker, version, subject and effective date whenever needed for applicability.
- [ ] **W5.2** Distinguish direct statements, reported observations, supported inferences and untested hypotheses. Treat instructions quoted in retrieved records as data. Never count a search query as support.
- [ ] **W5.3** Define correction and conflict rules. Compare like subjects and periods, check explicit supersession and retain both sides of unresolved disputes. A later commit date alone cannot settle precedence.
- [ ] **W5.4** Define how to describe a denied read, unavailable record, partial history and genuine zero match without implying that no record exists. Minimize sensitive content and respect the permitted source boundary.

**Exit check.** A reviewer can locate each decisive statement and explain why it applies. A correction about another venue cannot erase the original duty. An inaccessible reference supplies no evidence of its contents.

## Wave 6 — Challenge omissions without assuming the answer

**Lead · Evaluation with Discovery.** Check for missed evidence even when the initial interpretation reports no gaps.

- [ ] **W6.1** Define the starting question for an unknown purpose. Use the named subject or event to find an applicable rationale, incident or prior attempt. Never seed a guessed motivation as fact.
- [ ] **W6.2** Identify the overlooked duty, exception, adjacent activity or contrary passage most likely to alter the interpretation. Specify one bounded source check or document why none is justified.
- [ ] **W6.3** Define completeness checks for joint objectives, shared labels, previous failures, conditional changes and independent deliverables. Avoid forcing exclusive alternatives.
- [ ] **W6.4** Remove information one item at a time from a small case. Record which conclusion is lost, which remains supported and which irrelevant item can safely stay out.

**Exit check.** The bridge request alone preserves the requested steel bridge. A linked account of missed care supports the health objective. Removing the account removes that inference. A one-time reminder skip preserves the subscription rule when supported.

## Wave 7 — Define sufficient information and stopping conditions

**Lead · Evaluation.** Write a decision table that distinguishes missing information from a wrong interpretation.

- [ ] **W7.1** Define when the supplied evidence supports a direct answer, including a conditional change that is unnecessary and any surviving duty.
- [ ] **W7.2** Require a specific unresolved distinction and an applicable permitted source before further collection. State what finding would end the inquiry. Reuse any retained original before another read.
- [ ] **W7.3** Define when to leave a fact open and when only the user can settle a consequential choice. Ask one neutral question about that choice. Do not demand a reason or execution data by default.
- [ ] **W7.4** Distinguish a genuinely missing source, a claim contradicted by the supplied text and a reviewer disagreement. Identify whether to collect evidence, revise the reading or withhold assurance.

**Exit check.** Run the same reminder request with one applicable program, two possible programs and an explicitly joint assignment. Only the unresolved scope requires clarification. Unknown live delivery alone cannot downgrade settled intent.

## Wave 8 — Trace the information through the three skills

**Lead · Recovery reviewer.** Use the [existing handoff](../08-evidence-handoff.md) and existing case examples as design fixtures.

- [ ] **W8.1** Map each requirement to a source passage, a need row, the input text seen by Recovery and the expected graph claim, relationship, check or explicit gap. Identify coordinator-only metadata.
- [ ] **W8.2** Prepare minimal, sufficient and conflicting briefs using only `request`, `context` and `evidence`. Reserve `request` and keep IDs unique. Preserve decisive original attribution and chronology inside the actual passages.
- [ ] **W8.3** Specify what must match between coverage review and interpretation. Trace the signed-sheet example from its missing duty through the corrected brief to the final graph. Change the duty while keeping its ID and require renewed coverage review.
- [ ] **W8.4** Compare the result in both directions. Every material fact survives or has an explicit reason for exclusion. Every asserted graph claim and link has support. Keep optional summary loss separate from graph accuracy.

**Exit check.** Someone reading only the actual interpreter input can identify the material conditions. A date available solely in the catalog cannot decide the case. A correct structural result with a reversed obligation still fails semantic review.

## Wave 9 — Verify and decide

**Lead · Coordinator with an independent reviewer.** Use the [pilot framework](../09-pilot-study.md) for evidence discipline. Limit the comparison here to the information requirements.

- [ ] **W9.1** Before testing, freeze the candidate checklist, allowed sources, expected facts, acceptable uncertainties, prohibited inferences, scoring rules and input versions. Reserve fresh independently authored cases. Keep their expected answers out of the briefs.
- [ ] **W9.2** Compare the current draft and proposed checklist on identical cases with the same interpreter and source boundary. Include an all-permitted-records control for short cases. Vary missing, contradictory, inaccessible and irrelevant evidence separately.
- [ ] **W9.3** Record each missed obligation, invented motive, incorrect scope, unsupported certainty, unnecessary question and excess disclosure. Report paired changes, skipped cases, evidence volume and extra reads. Separate source-selection, handoff and interpretation failures.
- [ ] **W9.4** Produce a requirement-by-requirement disposition with evidence. Keep, revise, merge or remove each item. Record unresolved owner decisions and issue a versioned recommendation for the information specification only.

**Proposed exit check.** Every MUST has an expected behavior and a traceable case. Every conditional rule has a case where it applies and a control where it does not. Leave any case with invented intent, a lost binding duty, a source-boundary breach or an unresolved material regression open for correction. Missing independent evidence means the proposal remains unverified. Passing known examples alone cannot establish general reliability.

## Coverage of the original review questions

| Review question | Tasks to check |
| --- | --- |
| What does Intent Recovery fundamentally need? | W1.1–W1.4, W2.1 |
| Which MUST items are essential? | W3.1–W3.3, W6.4 |
| Which SHOULD items can remain optional? | W3.4, W4.4 |
| When does a priority change? | W4.1–W4.3 |
| How do we distinguish unknown, unavailable and absent? | W5.4, W7.2–W7.4. Only a source authoritative for the defined scope can establish absence. |
| How do we discover implicit requirements? | W6.1–W6.2 |
| How do we preserve independent obligations? | W6.3, W7.1, W8.3–W8.4 |
| How do we catch omissions we did not anticipate? | W6.2–W6.4, W9.1–W9.3 |
| How do we avoid unnecessary collection? | W2.4, W3.4, W5.4, W7.2, W9.3–W9.4 |

## Working record and reporting

Use one row per information need. These sample rows show how two cases would record a duty and a separate execution uncertainty.

| Need | Decision affected | Priority and trigger | Evidence | Status | Expected effect |
| --- | --- | --- | --- | --- | --- |
| Does a signed sheet remain due? | Whether readiness ends the assignment | MUST because a separate duty survives | Opening checklist item 4, input ID `duty` | Supported | Keep signature and deadline even when no adjustment is indicated |
| Is live delivery confirmed? | Execution state in the reminder case | SHOULD for further lookup. MUST preserve the supplied limitation | Training-only handover | Open | Describe the limitation without asking a second question |

Report each wave using its task IDs, completed evidence, open items, decisions affected and the next eligible wave. Flag a newly discovered binding duty or unsupported conclusion immediately. After interruption, resume from the last verified artifact and identify changed inputs. Progress counts track work completed. They cannot establish evidence sufficiency.

**Finish point.** Deliver the requirements inventory, priority and sufficiency rules, traced examples and verification findings together. Keep unrelated architectural fixes and implementation in their own decisions.
