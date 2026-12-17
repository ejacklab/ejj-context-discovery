---
format_version: 1
id: ejj.context-discovery.independence-results
kind: principle
category: architecture-and-design
severity: consider
checks: []
references:
  - ejj.context-discovery.evaluator-independence-plan
  - ejj.context-discovery.integrity-results
  - ejj.context-discovery.ei-01
  - ejj.context-discovery.ei-02
  - ejj.context-discovery.ei-03
  - ejj.context-discovery.ei-04
  - ejj.context-discovery.ei-05
  - ejj.context-discovery.ei-06
  - ejj.context-discovery.ei-07
  - ejj.context-discovery.ei-08
  - ejj.context-discovery.ei-09
---
# Evaluator independence in Codex

**14 December 2026 · Research v0.1 · Revision recommended**

[Independent semantic review remains mandatory](../integrity/README.md). This study found two practical reasons to hold a decision. A reviewer identified a defective question but returned ASK, and an unfinished graph changed after the coordinator copied it for review. Check the action against the stated defect and bind every review to the completed version. The evidence does not justify requiring a blind first pass on every case.

[Original plan](../plans/evaluator-independence.md) · [Event timeline](../../review/independence/progress.md) · [Audit and recommendation](09-audit.md)

| Wave | Evidence |
| --- | --- |
| 1 | [Baseline, risks and historical limits](01-baseline.md) |
| 2 | [Eligibility and conflict decisions](02-eligibility.md) |
| 3 | [Assignment templates and disclosure order](03-exposure.md) |
| 4 | [Coverage checks and omission exercise](04-coverage.md) |
| 5 | [Graph, question and wording review](05-meaning.md) |
| 6 | [Review history, disagreements and interruption](06-history.md) |
| 7 | [Paired development challenges](07-challenges.md) |
| 8 | [Matched comparisons, judgments and costs](08-comparison.md) |
| 9 | [Independent audit and required revisions](09-audit.md) |

## Replay

Use Python 3.12, PyYAML 6.0.3, jsonschema 4.26.0, Node 24 and a clean checkout of [Intent Recovery at ae81143](https://github.com/ejacklab/ejj-intent-recovery/tree/ae81143adcc08cc6c4d2c0593c2fe85ae66f7463). From the repository root run the following.

```sh
sh review/independence/verify.sh /path/to/ejj-intent-recovery
```

This verifies recorded files and comparisons and runs synthetic controls. The [packet generator](../../review/independence/trial/packets.py) and [anonymization script](../../review/independence/trial/anonymize.py) document the experiment. They create new files and are unnecessary for replay. The examples and key are now public. New blinded experiments require fresh material.
