---
format_version: 1
id: ejj.context-discovery.si-04
kind: principle
category: architecture-and-design
severity: consider
checks: []
references:
  - ejj.context-discovery.schema-integrity-plan
  - ejj.context-discovery.ir-05
---
# Which originals support this case?

[Wave 4](../plans/schema-evidence-integrity.md) applies the [evidence rules](../requirements/05-evidence.md) before interpretation and again before release.

## SI4.1 · Locate the passage

For each ID preserve the exact permitted passage and a locator that resolves inside the case. Include original speaker, subject, headings and effective period when they affect meaning. If decisive attribution is unavailable, keep applicability open.

| Source | Minimum locator and revision | Attribution to check |
| --- | --- | --- |
| Conversation | Thread and turn, quoted span, original or amended turn | Speaker versus quoted person |
| Upload | Attachment ID and section or row, supplied version | Issuer versus uploader |
| Working file | Workspace path and lines, observed snapshot or digest | Author or issuing office where established |
| Git | Repository, commit, path and lines | Issuer of rule versus committer |

Compare against the authorized original including qualifications. Preserve exact text in input and applicable metadata in the catalog. A matching digest against a trusted snapshot establishes equality only. Neither a commit nor a digest authenticates the speaker or proves truth.

## SI4.2 · Check the original grant and current access

After structural validation, call [provenance_errors](../../review/integrity/provenance.py) with three arguments.

1. The candidate snapshot.
2. A coordinator-held reference containing the original caseId and allowedSources plus input and catalog assembled independently from permitted originals. Never derive it from the candidate. A new passage requires independent verification within the original grant and a new review. Preserve prior versions separately.
3. A fresh set of IDs permitted for use and disclosure for these exact originals in this case. Confirm the snapshot remains applicable. Omit an ID if permission is withdrawn, uncertain or version-specific access no longer applies. Never reuse a grant by bare ID across cases.

Any error blocks use of this snapshot. Remove restricted material and derived claims, reassess and review a new candidate. An empty result establishes matching retained passages, groups and catalog entries within both grants. It cannot establish completeness. The caller owns the trusted reference and authorization checks.

| Lookup outcome | Bound on the conclusion |
| --- | --- |
| Denied | No authorization. Exclude the passage. |
| Unavailable | The named original could not be obtained. Its contents remain unknown. |
| Incomplete | Report which revisions or sections were examined. |
| No match | Only the stated query in the inspected scope returned nothing. |
| Confirmed absence | Require positive support such as the issuing office's exhaustive dated register explicitly recording no waiver for this venue. Cite that register and limit the conclusion to its scope. |

An unread record contributes no evidence. Keep lookup limitations separate from quoted input.

## SI4.3 · Check meaning manually

Read the original passage with adjacent headings and exceptions. Compare the claim to its actual evidence in both directions.

- Separate a direct measurement from “the usher reports a pass.” Attribute the report and preserve any dissenting test.
- Retain “might fail” as a hypothesis. A quotation of “send the list” records words only and grants no authority to send it.
- Label a derived finding as inference, cite all premises and explain the connection. A passed test removes adjustment only if the rule makes adjustment conditional. Check for surviving duties.
- Select only relevant permitted spans without secrets or unrelated personal data. If omission would change meaning, withhold the passage and report the limit. Never silently edit a quotation.

## SI4.4 · Verify the boundaries

Run `python3 -B -m unittest review.integrity.test_provenance -v` from the repository root. The [seven tests](../../review/integrity/test_provenance.py) simulate independent copies using synthetic fixtures. They include a matching control and rejection of a stale version, edited quote, restricted grant, changed boundary and missing trusted passage.

The final test reproduces three exact text matches. Apply these manual comparisons to the synthetic passages separately. Each passes equality while leaving the proposed conclusion unsupported.

| Proposed conclusion | Original passage | Manual finding |
| --- | --- | --- |
| East Hall no longer requires signature | “West Hall only. Waive signature.” | Wrong venue. Preserve East Hall’s existing duty. |
| Only one program is covered | “Thursday reminders for two programs share a label.” | Same label cannot select a program. Leave coverage open, including both. |
| The live display passed | “Training display passed.” | Wrong environment. Live status stays unknown. |

These examples demonstrate no real-world authentication. If the issuer, authority or applicable period cannot be established, preserve that uncertainty and withhold any dependent conclusion.
