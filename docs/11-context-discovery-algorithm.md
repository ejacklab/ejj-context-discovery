---
format_version: 1
id: ejj.context-discovery.algorithm
kind: principle
category: architecture-and-design
severity: consider
checks: []
references:
  - ejj.context-discovery.software-development-baseline
---

# Context Discovery algorithm v0.1

**Purpose** — Find and load the original information needed to understand the current software development request in ChatGPT Work or Codex. Preserve any material gaps for the next step.

## 1. Decide what matters

Start with the user's exact words. Information is relevant if it could change which task the user means, what is in scope, which requirements apply, or what the user authorized.

| Source | What to look for |
| --- | --- |
| Current request | Requested action, references, limits and exclusions |
| Recent conversation | The current topic, decisions, corrections and unresolved choices |
| Project goal | The outcome the work supports |
| Active requirements | Applicable behavior, constraints, exceptions and acceptance criteria |
| Codebase and documentation | Relevant original passages, definitions, tests and implementation at the applicable revision |

Use the sources that matter to this request. A self-contained request can finish at the first level.

## 2. Find and load the evidence

Use the three levels from the [software development baseline](10-software-development-baseline.md).

1. **L0 — Supplied context.** Read the request and relevant recent messages. Identify the project, active requirement and decisions where they apply. Check whether the latest instruction changes the topic or scope.
2. **L1 — Direct sources.** For each material gap, open the most direct permitted source. Prefer a named file, exact symbol or applicable requirement. Check the project and revision before relying on it.
3. **L2 — Targeted follow-up.** Follow a specific reference to a dependency, earlier decision, issue or commit only if it could resolve a remaining gap. Stay within the agreed scope.

A path or index helps locate evidence. Count a passage as loaded only when its content is available to the model. Prefer original text and code. Keep the surrounding conditions, exceptions and source location. If the source is too large, read the relevant sections in context and disclose any material truncation.

When sources disagree, preserve both readings and their provenance. Distinguish intended behavior from implemented behavior, and proposals from approvals.

## 3. Decide when to stop

```mermaid
flowchart TD
    A["Read request and supplied context"] --> B{"Any material gap or conflict?"}
    B -->|No| C["Finish with relevant evidence"]
    B -->|Yes| D{"Any useful permitted check within limits?"}
    D -->|No| E["Finish with evidence and unresolved gaps"]
    D -->|Yes| F["Select a feasible source and read it"]
    F --> G["Record the result and reassess all gaps"]
    G --> B
```

Set a finite lookup allowance for the request before searching external sources. Use any existing investigation limits. Before each lookup, identify what the result could change. Consider only checks that fit the remaining depth, lookup allowance and context capacity. If one source is too expensive or inaccessible, consider other feasible sources. Count failed external attempts against the same lookup allowance. Do not repeat an unchanged search.

- **Sufficient.** No identified gap could materially change the understanding of the request. Stop collecting.
- **Incomplete.** A material gap remains and no useful permitted check fits the remaining limits. State what is missing, why it remains open and what it could change. An inaccessible source does not establish that the information is absent.

Pass the relevant original evidence, source references and unresolved gaps to the next step. No intermediate document is required. Ending discovery does not approve an interpretation or authorize execution.
