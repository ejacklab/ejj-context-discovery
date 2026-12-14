---
format_version: 1
id: ejj.context-discovery.si-08
kind: principle
category: architecture-and-design
severity: consider
checks: []
references: []
---
# Verify what reaches Intent Recovery

## SI8.1 · Project the reviewed text

Send exactly the reviewed `input` to the [interpreter](https://github.com/ejacklab/ejj-intent-recovery/blob/ae81143adcc08cc6c4d2c0593c2fe85ae66f7463/src/skills/ejj-intent-recovery/SKILL.md). Preserve the nonempty original `request` and any supplied `context` and `evidence` maps unchanged. Reserve `request` and use unique IDs across the maps. Include decisive original headings, speakers, effective dates and corrections within the passages. If they are unavailable, leave applicability open. A catalog date or JSON key order cannot establish chronology.

Keep the catalog, review labels, search hypotheses, permissions, budgets and logs outside the projection. The validation helper receives the projected input and the graph after interpretation. A revision or change to a passage invalidates the previous review even when its ID survives.

## SI8.2 · Replay the helper

Run `python3 -B -m unittest discover -s review/integrity -p test_compatibility.py` with Node and a clean upstream checkout at `ae81143` selected by `EJJ_INTENT_ROOT`. The [tests](../../review/integrity/test_compatibility.py) use the default graph mode with `{input, graph}`, compare `--v01` separately and send the prior packet plus a complete `next` input to `--revise`.

Changing the duty under its original ID marked it stale and removed the sheet node. Removing the test and declaring `withdrawn: ["test"]` removed the readiness claim and its check. Neither draft is final. Reinterpret the entire updated brief and review changed meanings even if the IDs still resolve. The helper rejected the entire case envelope, a missing goal check and an unknown withdrawal.

## SI8.3 · Trace positive readings in both directions

| Original evidence | Graph and reverse check | Optional summary |
| --- | --- | --- |
| [Exit signs](../design/examples/02-reviewed-result.json) · Tonight’s request and the balcony criterion establish what readiness means. The usher confirms readability. The checklist requires a signed sheet before doors open even without changes. | Request and brief support preparation, the reading goal, the practical purpose and their contribution edge. Brief and test support the state and check. The criterion holds without adjustment, so leaving the signs alone suffices for visibility. Only the duty passage supports the separate sheet. No further sign adjustment is indicated. | RESOLVED preserved the no-adjustment finding and signed deadline. |
| [Riverside](../design/examples/03-open-scope.json) · Friday’s exclusion is explicit. The calendar names two runs without a default. The handover lacks a tag and shows training data. | Request supports the one-time exclusion. Calendar and handover support shared-label uncertainty. Training data cannot establish live delivery. Coverage and purpose remain open. There is no supported goal path requiring a check. Ask which runs, allowing both. | PARTIAL preserved the question. Missing motivation alone would not require one. |

A disagreement between reviewers about summary classification calls for comparing the graph and sources. It creates no user decision. The actual choice of reminder coverage does.

## SI8.4 · Four structural passes that fail meaning review

| Change to the positive fixture | Failure and correction |
| --- | --- |
| Replace duty with “No signed sheet is required tonight.” | The retained graph still demands a sheet. Reopen coverage and interpret the waiver. |
| Remove tonight from the visibility test. Put its effective period only in catalog metadata. | Switching the catalog date between tonight and yesterday produces identical interpreter inputs. The graph still claims tonight is confirmed. Supply dated original evidence or leave readiness and the need for adjustment unverified. |
| Replace the reason with avoidance of an insurance penalty. | The cited brief says nothing about insurance. Remove the invention and retain only the stated visibility purpose. |
| Add a Friday desk assignment explicitly covering both Riverside programs. | The old graph still asks which programs. Preserve both, remove the coverage gap and question, and retain the unverified live status and unknown purpose. |

All four test methods passed. The unchanged helper accepted each deliberately wrong reading. The judgments above are manual comparisons of constructed packets. These probes do not measure how often a model produces an error.
