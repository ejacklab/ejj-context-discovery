---
format_version: 1
id: ejj.context-discovery.si-02
kind: principle
category: architecture-and-design
severity: consider
checks: []
references:
  - ejj.context-discovery.si-01
  - ejj.context-discovery.information-model
---
# What a candidate snapshot can establish

[Baseline](01-baseline.md) · Wave 2 · Draft 0.2 · [Original field meanings](../design/02-information-model.md)

## SI2.1 · Field dictionary

The following fields occur once unless marked optional (?). Text is a nonblank string. Lists marked + require one or more items, * permits zero. ID lists have distinct entries. Reviewers can inspect permitted originals and the bounded case. Only input goes to the interpreter. Only input and graph go to the graph helper. Internal records are never evidence by themselves.

| Writer and section | Fields and meaning |
| --- | --- |
| Coordinator · identity | schemaVersion is the string `0.2`. caseId is inquiry text. revision is a positive integer. producers lists contributing actor IDs (+). allowedSources lists permitted boundaries (+). |
| Discovery · input | request is the original utterance. context? and evidence? each map unique source IDs to original passages (+). |
| Discovery · catalog (+) | Each source has id and locator text. Optional version, speaker and effective text identify applicability. corrects? lists earlier IDs (+) and requires scope text. |
| Discovery · needs (+) | Each question has id, question, note and topic (outcome, scope, duty, purpose, history, state or other). priority is must or should. status and refs follow SI2.2. |
| Coordinator · operations | budget holds nonnegative integer maxLookups, maxReturns and returnsUsed. lookups (*) records actor, need ID, target, result (found, no_match, denied, unavailable or partial) and note?. Counts and events require separate history checks. |
| Recovery · graph? | nodes (+) carry id, text and roles (+) from the upstream vocabulary. edges (*) carry from, to and type (helps, includes or challenges). checks (*) carry from, to, note and sufficiency and necessity (yes, no or open). Each row cites refs (+), basis? (explicit by default or inference) and note? required for inference. question holds one question or null. |
| Evaluation · review? | revision identifies the candidate. reviewer identifies the assessor. inspected lists checked source IDs (+) including request. challenge and reason record the countercheck and rationale. affected lists need IDs (*). decision and next? follow SI2.2. |

## SI2.2 · Determine the phase by presence

| Phase | graph | review decision |
| --- | --- | --- |
| Unreviewed brief | absent | absent |
| Coverage decision | absent | DISCOVER, FORWARD or STOP |
| Interpreted candidate awaiting audit | present | absent |
| Graph decision | present | DISCOVER, REVISE, RELEASE, LIMITED, ASK or STOP |

Only DISCOVER and REVISE require and allow next, a specific follow-up, and require nonempty affected. ASK requires question text. RELEASE and LIMITED require a null question. Null is forbidden elsewhere. Omission means no record of that step. An empty lookup list reports zero recorded attempts. Neither absence nor an empty list proves permission, completion or approval.

A request alone suffices as interpreter input. Every case snapshot separately accounts for outcome, scope and duty with must priority. Each row records a reason. Use supported for an answer or conflict for competing passages, citing at least one source ID even when both passages share it. Use open for unresolved meaning or observations and na for genuine inapplicability. Their refs may be empty if no applicable passage is available. Optional history needs no placeholder. Missing review prevents certification.

## SI2.3 · Decode before validation

Use [loads then validate](../../review/integrity/shape.py) on the original JSON. Decoding rejects duplicate keys at every level, including equivalent escaped names, and nonfinite numbers. A pre-parsed dictionary cannot reveal discarded duplicates. The [2020-12 schema](case.schema.json) rejects blank text, unknown fields, unsupported versions and empty required lists. Omit unused source maps. Preserve original wording. Reserve `request` for the utterance. Reject the literal source ID `null` and IDs with surrounding whitespace. Source maps are open only for named records. Cross-map uniqueness, references, graph semantics and review continuity need additional checks.

## SI2.4 · Replay without migration

Read 0.1 records with strict decoding and the original schema for historical inspection. Retain their source version and limitations. Never turn an earlier verdict into a new approval by changing the label. For active use, re-establish evidence, permissions and history. If history cannot be verified, withhold assurance. The [shape examples](../../review/integrity/test_shape.py) use version-only copies exclusively as synthetic fixtures.

| Phase | Valid example | Rejected variation |
| --- | --- | --- |
| Brief | Observation alone with three open needs and no review | Delete duty row |
| Coverage | Reconstructed FORWARD on the corrected brief | Claim RELEASE before graph |
| Interpreted | Signed-sheet graph before audit | Inject unknown node field |
| Decision | Riverside ASK or signed-sheet RELEASE | Omit the ASK question or attach a question to RELEASE |

Run `python3 -B -m unittest discover -s review/integrity -p test_shape.py` from the repository root with jsonschema 4.26.0. Passing establishes structural compatibility only.
