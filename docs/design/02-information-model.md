---
format_version: 1
id: ejj.context-discovery.information-model
kind: principle
category: architecture-and-design
severity: consider
checks: []
references:
  - ejj.context-discovery.skill-architecture
  - ejj.context-discovery.material-gaps
  - ejj.context-discovery.evidence-handoff
  - ejj.context-discovery.operating-flow
---
# Information requirements and case schema

**2 of 3 · Proposed design v0.1 · [Architecture](01-skill-architecture.md) · [Operating flow](03-operating-flow.md)**

A user can start with one sentence. **MUST** means the workflow must account for the information, including an honest statement that it is unknown. It never requires the user to fill out a form. **SHOULD** means preserve the information when available and useful. Its absence alone consumes no lookup and blocks no result.

## 1. Decide which facts matter

| Information | Default | What to preserve when present | If missing |
| --- | --- | --- | --- |
| Original utterance | MUST | Verbatim request, complaint, observation or correction and any supplied brief in scope | No usable utterance means no recovery call. Never compose a request for the user. |
| Outcome | MUST | Requested action, affected people, observable success, explicitly valued ends | Keep the known request. Mark the end open if no evidence establishes it. |
| Scope | MUST | Subject, objects, event, date or period, exclusions, one-time versus recurring, compatible readings | Keep common scope. Ask only if an essential choice remains after review. |
| Duties and limits | MUST | Binding method, safety or privacy constraint, separate deliverable, deadline, cancellation or exception | Distinguish “none stated in the reviewed material” from “no rule exists.” |
| Attribution and support | MUST for every retained claim | Actual source IDs, applicable version, quotation and speaker or time where they affect meaning | Remove unsupported assertions. Record an inference only with its basis. |
| Contrary evidence and corrections | MUST when applicable | Both readings, what changed, affected period and any explicit supersession | Preserve unresolved disagreement. Recency alone does not establish precedence. |
| Missing meaning versus external condition | MUST when material | Which interpretation changes, or what real-world condition is unverified | Keep a missing decision separate from missing execution information. |
| Practical reason, prior attempt or history | SHOULD by default | Earlier failure, consequence, beneficiary and reason for intervention | Leave motive open without demanding an explanation. |
| State observations, related activities and terminology | SHOULD by default | Measurements, aliases, adjacent events, related decisions and provenance detail | Omit irrelevant detail. Never invent a measurement, identity or relationship. |

**Promotion test.** Compare two plausible values using the same actor and period. If changing the fact changes the goal, scope, duty or an essential qualification of success, mark it MUST and record why. For example, a past printing problem becomes mandatory when it reveals a binding privacy constraint. A training screenshot may matter to whether a setting is live without changing what the user wants. See [material gaps](../06-material-gaps.md).

This classification applies to what Discovery pursues. It never permits silent deletion of user-supplied constraints, qualifications or inconvenient counterevidence. When a record cannot be shared, preserve the access limitation without copying restricted contents.

## 2. Keep one versioned case in the current task

[Draft JSON Schema 2020-12](case.schema.json) defines exchange snapshots. [Omitted duty](examples/01-omitted-duty.json), [reviewed result](examples/02-reviewed-result.json) and [open scope](examples/03-open-scope.json) illustrate the same format. All are synthetic. A snapshot may live entirely in the conversation. The design requires no persistent store.

```mermaid
flowchart LR
    C["Case ID and revision"] --> B["Allowed sources, budgets and lookup outcomes"]
    C --> N["Information needs"]
    C --> T["Input with exact source text"]
    C --> P["Ordered source catalog"]
    N -->|refs| T
    P -->|ID| T
    T -->|only this object goes to Recovery| G["Intent graph"]
    G -->|refs| T
    V["Evaluation decision"] -->|revision| C
    V -->|inspected IDs| T
    V -->|affected IDs| N
```

| Field | Owner | Requirement and meaning |
| --- | --- | --- |
| `schemaVersion`, `caseId`, `revision` | Coordinator | MUST. Version of this format, isolated inquiry ID and increasing positive candidate revision. A matching prompt never merges cases. |
| `producers`, `allowedSources` | Coordinator | MUST. IDs of participants who produced the brief or graph, and a finite list of permitted source boundaries. Actual access and task authority still apply. |
| `budget` | Coordinator | MUST. Nonnegative `maxLookups`, `maxReturns`, `returnsUsed`. Keep the same limits across all retries of this inquiry. |
| `input` | Discovery | MUST. The sole copy of text sent to the interpreter. Only `request` is always required. |
| `catalog[]` | Discovery | MUST. One entry per input ID, including `request`, in source order. Each has `id` and `locator`. Provenance fields below qualify individual records. |
| `needs[]` | Discovery | MUST. At least outcome, scope and duty. Add rows for material distinctions. These are evidence questions, not final intent claims. |
| `lookups[]` | Coordinator | MUST, possibly empty. Cumulative attempts outside the supplied set by any participant. Record `actor`, `need`, `target`, `result` and an optional safe `note`. |
| `graph` | Recovery | Absent before interpretation. MUST for a final answer from the reviewed workflow. Keep the exact four upstream fields. |
| `review` | Evaluation | Absent on an unreviewed candidate. MUST at a decision point. Applies to this revision only. Absence is never approval. |

### Source catalog

A locator identifies a turn, upload and section, or file and line range. For mutable sources record `version` as a commit, content digest or identified snapshot when available. Use `speaker` and `effective` for known attribution and effective period. These SHOULD be recorded and become essential if they distinguish conflicting readings. A lookup timestamp cannot substitute for an effective date.

Give a separately supplied correction its own source ID. Optional `corrects` points to earlier source IDs and needs a `scope` describing precisely which part changed. Record a correction only when supported. A conflicting claim without established precedence remains a conflict. Recovery sees only the input. Preserve original speaker labels, effective dates and correction cues within the quoted passages whenever they determine meaning. Use the source's own headings or surrounding text. If a passage contains a sequence of corrections, keep it intact under one ID. JSON key order and catalog metadata cannot establish chronology for the interpreter. Where the original text cannot establish decisive attribution or timing, leave applicability open.

### Information needs

Each row has a stable `id`, a `topic`, the `question` being investigated, `priority`, `status`, `refs` and a short `note`. The note explains materiality, applicability, competing evidence or the limit of the inquiry. It is never injected as source text.

| Status | Meaning and required support |
| --- | --- |
| `supported` | Applicable evidence answers this question. Cite at least one input ID. |
| `open` | No adequate answer. Cite any relevant partial evidence and identify what is missing. Empty refs are allowed. |
| `conflict` | Incompatible claims remain. Cite each side and distinguish passages in the note if they share one source. |
| `na` | This dimension does not apply in the present scope. Explain why. Never use this to hide a denied lookup. |

One source can answer several questions. One question can point to many sources. The same distinction can have a local need ID and a different graph node ID. Connect them through cited sources and meaning. Their identifiers belong to different namespaces.

### Review record

`revision` binds the decision to the candidate. `reviewer` must identify a separate participant. `inspected` names original input sources actually checked, including the request. `challenge` records the independent search for an omission or counterexample and its result. `affected` contains need IDs. Use `reason` to explain the decision and cite any relevant graph IDs. `next` is required for DISCOVER and REVISE only. Specify a bounded action and what would settle it. The [decision table](03-operating-flow.md#decision-table) governs routing.

A reviewer who finds a missing record records its location in the lookup and task. Only Discovery adds its text. Version the candidate again and clear its old review when changing the brief, needs or graph. Preserve prior decisions separately for the duration of the case. A changed budget counter or appended review log alone does not change the evidence version.

## 3. Project into the existing skill

Only the following object crosses the interpretation boundary. This example is the input from the [reviewed case](examples/02-reviewed-result.json).

```json
{
  "request": "Get the exit signs ready for tonight's show.",
  "context": {
    "brief": "Guests must be able to read the signs from the balcony. Adjust only if needed.",
    "duty": "Give me a signed check sheet before doors open even if nothing changes."
  },
  "evidence": {
    "test": "The usher confirmed tonight's signs are readable from the balcony."
  }
}
```

Use nonempty source strings, unique IDs across both maps and the reserved ID `request` for the original message. Omit unused maps. Preserve valid supplied IDs. For new IDs use a letter followed by letters, digits, underscores or hyphens. Never turn an agent's summary, a search query, a review verdict or a missing file into evidence. A user correction about an existing case is a named source unless the user replaces the request itself.

The [upstream contract](https://github.com/ejacklab/ejj-intent-recovery/blob/ae81143adcc08cc6c4d2c0593c2fe85ae66f7463/src/skills/ejj-intent-recovery/SKILL.md) owns the meaning of the result.

| Returned field | Content |
| --- | --- |
| `nodes` | Claims with ID, roles, standalone text and source refs. Separate `state` from `gap`. Mark inferences with a basis and a short supporting note. |
| `edges` | Directed `helps`, `includes` and `challenges` relationships with source refs. |
| `checks` | One sufficiency and necessity check per distinct direct or indirect contributor–goal pair, each judgment `yes`, `no` or `open`, with note and refs. |
| `question` | Null or one essential question associated with a gap. |

For the existing validation helper pass exactly `{input, graph}`. Its derived `review.conditions` and `review.intentGaps` are node ID lists. They belong to the helper output and must never overwrite the case's evaluator decision. See the [handoff example](../08-evidence-handoff.md).

## 4. Validation responsibilities

1. **JSON Schema** checks snapshot shape, required topics, allowed values, phase-specific decisions and required follow-up fields. It checks the outer graph shape and delegates graph internals to the upstream contract.
2. **Cross-record checks** require catalog and input IDs to match exactly, unique need IDs, all refs to resolve in the correct namespace, reviewer separation, matching revision and budget compliance. Correction links must point to other applicable sources. Prevent correction cycles. Never reuse a stale verdict.
3. **Upstream helper** checks the supplied graph's structural rules and references. It cannot authenticate sources or prove that a claim follows from them.
4. **Independent review** judges materiality, source applicability, omissions, contradictions, meaning, complete path checks and whether another inquiry would help. No numeric coverage score can waive a missing binding constraint.
