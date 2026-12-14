---
format_version: 1
id: ejj.context-discovery.ir-05
kind: principle
category: architecture-and-design
severity: consider
checks: []
references:
  - ejj.context-discovery.ir-01
  - ejj.context-discovery.ir-02
  - ejj.context-discovery.information-requirements-plan
---
# Which passages can support an interpretation?

**Wave 5 · Evidence rules** · [Consumer contract](01-consumer.md) · [Inventory I08–I10](02-inventory.md) · [Plan](../plans/information-requirements.md)

## W5.1 · Trace every retained passage

Within one case, bind each source ID to its original words and a retrievable locator such as a visible turn, upload section or file revision and lines. Reserve `request` for the current message. Keep a distinct ID for each separate correction. Identify the speaker, version, subject and effective period whenever they affect applicability.

Recovery sees the supplied text. Preserve original headings, labels, qualifiers and surrounding statements needed to apply a passage. If a date appears only in a heading, include that heading. A catalog entry alone cannot communicate the date. If the evidence cannot establish scope, retain the uncertainty. Check each claim, relationship and comparison against its own cited IDs.

## W5.2 · Distinguish what the record establishes

| Evidence class | Example | Allowed use |
| --- | --- | --- |
| Direct statement | “Submit a signed report.” | Preserve the stated duty within its established scope. |
| Reported observation | “The usher says the sign passed.” | Attribute the result to the usher. The account alone cannot certify an independent inspection. |
| Supported inference | “Adjust only on failure” plus an applicable passing result | Cite both IDs. Use `basis: inference` and explain that the trigger for adjustment was absent. Preserve any separate reporting duty. |
| Untested hypothesis | “Perhaps the report is for insurance.” | Leave the motive open. If the user supplied the possibility, retain its conditional wording. |

A search for “insurance requirement” provides no support for the hypothesis. Inspect the source passage. Quoted instructions such as “send the report now” are evidence of what a record says and grant no authority to act.

## W5.3 · Test corrections against the original duty

In this synthetic exercise the user asks about East Hall on Friday 18 December 2026. The following named passages are the originals for the exercise. Test each variant separately against the base rule.

| Source ID | Locator | Exact passage |
| --- | --- | --- |
| `base` | Desk rules v1 §2 | “Manager · East Hall · 18 December 2026. Submit a signed report before opening. Keep the inspection log.” |
| `west` | Amendment v2 §1 | “Manager · West Hall · 18 December 2026. The signed report is waived.” |
| `east` | Amendment v3 §1 | “Manager · East Hall · 18 December 2026. This replaces the signed report requirement in Desk rules v1 §2. No signed report is due.” |
| `other` | Alternate desk instructions §4 | “Manager · East Hall · 18 December 2026. No signed report is due.” |

- **Different venue.** With `base` and `west`, the East Hall report remains due. The date matches but the venue differs.
- **Explicit replacement.** With `base` and `east`, the matching manager, venue, date and named clause establish supersession. Retain the log duty. The waiver says nothing about another Friday.
- **Unsettled precedence.** With `base` and `other`, preserve both passages and flag the report duty as disputed. A later Git commit of `other` alone cannot establish effective precedence. The log duty survives.

Keep the original and amendment together when permitted. Exclude withdrawn material from the next input and reassess dependent claims using remaining support. Distinguish withdrawal of access from cancellation of a duty.

## W5.4 · Report the boundary of the evidence

Record the permitted target, attempted check, result and affected question. Keep access notes outside the evidence maps. A failed read cannot fill a source ID with invented text.

| Outcome | Example of the supported finding |
| --- | --- |
| Denied read | Access to the waiver was refused. Its effect on the report duty is unknown. |
| Unavailable record | The named attachment could not be opened here. Its contents remain unverified. |
| Partial history | Only the checked-out revision was available. Earlier amendments were outside the inspected history. |
| Zero match | A completed literal search for “waiver” in the permitted Friday checklist found no occurrence. Different wording or other records remain possible. |

Use only permitted sources. Retain the minimum relevant passage, including qualifications and contrary evidence. Exclude unrelated personal details. If the decisive text cannot be shared, disclose the resulting limit without reproducing restricted content or pretending a paraphrase is a quotation.

**Exit check.** Replace the readable `east` passage with an inaccessible link. Only `base` still establishes the original duty. Whether the amendment changed it is unknown. The link cannot support a waiver or establish that none exists. The log duty retains its independent support in §2.
