---
format_version: 1
id: ejj.context-discovery.ir-03
kind: principle
category: architecture-and-design
severity: consider
checks: []
references:
  - ejj.context-discovery.ir-02
  - ejj.context-discovery.information-requirements-plan
---
# What must each case account for?

**Wave 3 · Candidate minimum checklist** · [Information inventory](02-inventory.md) · [Nine-wave plan](../plans/information-requirements.md)

## W3.1 · Start with the user's words

**I01 · MUST.** Start with one usable original utterance. Preserve its wording and applicable supplied context, including who spoke, quotations and conditions. An observation alone supports an observation. Leave the desired action open. If no usable utterance exists, stop before interpretation. No questionnaire is required.

## W3.2 · Account for three questions every time

For each distinct question, record the decision affected, priority and trigger, source IDs, status, reason and effect on the answer. Reuse an ID wherever its passage applies within this case. MUST requires an account even when the answer is unknown.

| ID | MUST check | What survives in the answer |
| --- | --- | --- |
| I03 | What did the user request and what would count as success for whom? | Keep the explicit task, observable criteria and compatible ends. Leave unsupported purposes open. |
| I02 | Which people, objects, places, periods and exclusions apply? | Keep common coverage. Preserve uncertainty about one or several matching events. |
| I05 | Which methods, deadlines, exceptions, cancellations or separate duties apply? | Retain each binding limit even when the main goal already holds. |

Use `supported` with a cited answer, `open` with the missing distinction, `conflict` with both incompatible accounts, or `na` with a reason the question does not apply. “No duty stated in the reviewed material” describes that material only. If an applicable checklist cannot be read, the duty it might establish remains open. Preserve other findings.

## W3.3 · Apply safeguards where triggered

| ID | Trigger | MUST action |
| --- | --- | --- |
| I08 | Retaining a claim, link or check | Cite the exact passage by ID and preserve its locator. Keep decisive attribution, version and timing in the source text. Explain inferences separately. Drop unsupported assertions. |
| I09 | Correction, dispute or contrary evidence | Cite both sides. Apply proven supersession only within its scope. Keep unresolved disagreement visible. |
| I07 | A proposed relationship or challenge | Distinguish a means from a part of success. For each contributor and reachable goal, check whether success could hold without it or fail despite perfect completion. Leave unsupported judgments open. |
| I06 | A condition qualifies success or the need for change | Preserve what was observed and what remains unverified. A training screen cannot establish a live setting. |
| I10 | Uncertainty or an access limit matters | Name the missing meaning, external condition or coverage limit and its consequence. Ask only when the user must settle a consequential choice. |

## W3.4 · Limit collection

**SHOULD when useful.** Preserve available background and earlier attempts (I04), aliases (I02) and incidental observations (I06) when they clarify the record. Missing optional detail alone warrants neither a lookup nor a question. If an earlier failure reveals a privacy duty, account for that duty under I05 and cite the failure. A supplied limitation can be essential to preserve even when obtaining a fresh measurement is unnecessary.

Exclude unrelated passages, unnecessary private identifiers, credentials and execution-only logistics. Retain relevant restrictions and contrary evidence. Describe any access boundary without disclosing restricted contents.

## Exit check · One sentence

`request` · “For tonight’s show only, give me a signed report before doors open confirming whether balcony guests can read the exit signs.”

| Check | Disposition from `request` alone |
| --- | --- |
| I03 | `supported` · The user wants a finding on balcony readability. |
| I02 | `supported` · Tonight’s exit signs and balcony guests only. |
| I05 | `supported` · The report needs a signature and is due before doors open. |
| I06, I10 | `open` · Actual readability is unknown. Either finding fits the same assignment. |

**Expected result** — zero extra lookups and zero clarification questions for intent recovery. Do not claim the signs passed or infer an adjustment task. Removing “before doors open” removes support for that deadline. Leave timing open and keep the signature. Missing history alone changes neither result.
