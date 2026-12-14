---
format_version: 1
id: ejj.context-discovery.integrity-results
kind: principle
category: architecture-and-design
severity: consider
checks: []
references:
  - ejj.context-discovery.ir-03
  - ejj.context-discovery.schema-integrity-plan
  - ejj.context-discovery.si-01
  - ejj.context-discovery.si-02
  - ejj.context-discovery.si-03
  - ejj.context-discovery.si-04
  - ejj.context-discovery.si-05
  - ejj.context-discovery.si-06
  - ejj.context-discovery.si-07
  - ejj.context-discovery.si-08
  - ejj.context-discovery.si-09
---
# Schema and evidence integrity

**14 December 2026 · 9 waves · 36 tasks · v0.2 accepted as a candidate specification**

**Independent semantic review is mandatory.** Before sending a clarification question or releasing a graph, an independent reviewer must check the interpretation against permitted originals, including any duties or valid options it may omit. Automated checks alone cannot authorize delivery.

Start with the [minimum information checklist](../requirements/03-checklist.md). Use the detailed information requirements as supporting guidance. The [schema](case.schema.json) describes one snapshot. The coordinator also needs independent evidence of access, review and dispatch. Evaluation checks the interpretation against the originals, including any choices that the proposed question would exclude.

The [plan](../plans/schema-evidence-integrity.md) remains frozen as proposed. This index and the [event timeline](../../review/integrity/progress.md) record its execution.

| Wave | Output | Verification |
| --- | --- | --- |
| 1 | [Baseline, fixtures and I01–I10](01-baseline.md) | Reproduced 22 controls and 10 probes |
| 2 | [Field dictionary and phases](02-shape.md) | 8 shape tests |
| 3 | [Identities, references and graph paths](03-references.md) | 7 reference tests |
| 4 | [Provenance and access](04-provenance.md) | 7 tests and 3 applicability examples |
| 5 | [Corrections, conflicts and withdrawal](05-revisions.md) | 6 tests and 6 paired readings |
| 6 | [Review continuity](06-continuity.md) | 16 tests of predecessor, handoff and review |
| 7 | [Transitions and interruption](07-operations.md) | 5 operations tests |
| 8 | [Intent Recovery compatibility](08-compatibility.md) | 4 tests plus manual meaning checks |
| 9 | [Independent comparison and recommendation](09-verification.md) | 8 fresh cases, 1 automated miss |

## Replay the checks

From the repository root use Python 3.12.14, jsonschema 4.26.0, PyYAML 6.0.3 and Node 24.22.3 as [recorded](../../review/integrity/versions.txt). Set the path to a clean checkout of [Intent Recovery at ae81143](https://github.com/ejacklab/ejj-intent-recovery/tree/ae81143adcc08cc6c4d2c0593c2fe85ae66f7463).

```sh
upstream=/path/to/ejj-intent-recovery
sha256sum --quiet -c review/integrity/frozen.sha256
(cd review/integrity/independent && sha256sum -c ../withheld.sha256 first-pass.sha256)
sh review/integrity/replay.sh "$upstream"
node "$upstream/tools/progress.mjs" review/integrity/waves.jsonl
```

The [baseline manifest](../../review/integrity/baseline/manifest.json) identifies historical inputs. Replay verifies the baseline, runs the tests and prints the [comparison](../../review/integrity/comparison.json). Compare the fresh rows with the [independent assessment](../../review/integrity/independent/first-pass.md) and [key](../../review/integrity/independent/key.json) separately. Replaying the mechanics cannot reproduce an independent first reading.
