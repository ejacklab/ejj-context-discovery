---
format_version: 1
id: ejj.context-discovery.si-01
kind: principle
category: architecture-and-design
severity: consider
checks: []
references:
  - ejj.context-discovery.schema-integrity-plan
  - ejj.context-discovery.ir-03
  - ejj.context-discovery.information-model
---
# What v0.1 can and cannot verify

[Integrity plan](../plans/schema-evidence-integrity.md) · Wave 1 · Baseline v1

## SI1.1 · Freeze the inputs

The [manifest](../../review/integrity/baseline/manifest.json) identifies local files by digest. Local HEAD 05107a9 tracks only LICENSE. The [checklist](../requirements/03-checklist.md), [design](../design/02-information-model.md), schema and [observations](../../review/supervisor/observations.txt) are working files. The upstream helper came from a clean checkout at ae81143. All seven design, fourteen frozen information and five output checksum entries matched.

## SI1.2 · Reassemble the cases

All records are synthetic. In exit-signs, revision 1 DISCOVER locates the omitted checklist item. [Reconstructed revision 2](../../review/information/rev2.json) FORWARD adds the signature and deadline. Revision 3 RELEASE adds the graph without changing the reviewed input, catalog, needs, source boundary, budget or lookup history. One return and three lookups were recorded. Riverside ASK is a separate inquiry with unresolved coverage. [Sequence checks](../../review/integrity/baseline/sequence.py) establish fixture consistency only. They cannot prove an independent review occurred.

## SI1.3 · Trace obligations

Discovery supplies passages. Evaluation examines their use. Recovery consumes only the input. An unresolved answer can be legitimate even when accounting for it is mandatory.

| ID | Owner | Source → consumer | Failure | Validation layer |
| --- | --- | --- | --- | --- |
| I01 | Discovery | Original words → Recovery | Invented request | Shape and original comparison |
| I02 | Discovery | Assignment and calendar → Recovery | Wrong program or period | Applicability review |
| I03 | Recovery | User and brief → goal reader | Activity replaces success | Semantic review |
| I04 | Discovery | Relevant incident if available → Recovery | Unsupported motive or lost obstacle | Review materiality |
| I05 | Discovery | Checklist item 4 → Recovery | Signature or deadline lost | Review binding text against graph |
| I06 | Recovery | Applicable test → graph reader | Unverified state asserted | Review scope of observation |
| I07 | Recovery | Supported links → evaluator | Missing path check | Helper and semantic review |
| I08 | Discovery | Passage ID and version → evaluator | Misattributed claim | Reference and source checks |
| I09 | Evaluation | Correction and prior account → coordinator | Stale verdict | History and applicability review |
| I10 | Coordinator | Unknowns and access outcomes → evaluator | False certainty | Boundary and uncertainty review |

I04 background and I06 measurements need no automatic lookup. Preserve a supplied qualification when it changes success. Apply I09 when a change or dispute exists.

## SI1.4 · Replay the prior checks

Run `sh review/integrity/baseline/replay.sh /path/to/ejj-intent-recovery` with the pinned checkout. [Expected outcomes](../../review/integrity/baseline/expected.txt) came from the original observations before candidate development. The recovered scripts retain the original controls and probe values. Only checkout selection, revision pinning and assertion safety changed. The sequence check is additional. The documentation preflight counts 38 links now versus 35 originally. The [mechanical results](../../review/integrity/baseline/results.txt) match all 32 original outcomes.

The 16 shape controls rejected blank requests, extra metadata, reserved IDs, missing follow-up, empty affected list, missing duty, downgraded duty, unsupported positive finding, correction without scope, ASK without question, FORWARD with graph, RELEASE with question, extra next action, uninspected request, another non-null RELEASE question and RELEASE without graph. Six consistency controls rejected revision mismatch, reviewer overlap, excess reads, dangling source, unknown affected need and mismatched catalog.

Each probe independently changes revision 3. All ten passed schema validation.

| Mutation | Baseline result and reason | Required safeguard |
| --- | --- | --- |
| Returns reset | Passed within maximum | Compare dispatch history |
| Lookups cleared | Passed below maximum | Reconcile cumulative attempts |
| Duty reversed | Passed with intact IDs | Invalidate coverage and reassess text |
| Only request inspected | Passed minimum membership | Verify material passages inspected |
| Stale revision | Consistency rejected unequal revisions | Retain check |
| Self-review | Consistency rejected producer overlap | Retain separation |
| Missing source | Consistency rejected unresolved need reference | Retain resolution |
| Renamed case | Passed nonempty name | Bind approval to inquiry |
| Narrowed boundary | Passed nonempty list | Recheck every included record |
| Goal check removed | Helper rejected incomplete checks | Repair graph |

Six acceptances expose gaps in assurance. These diagnostic changes cannot estimate real error rates. Fresh cases remain separate under supervisor control for Wave 9.
