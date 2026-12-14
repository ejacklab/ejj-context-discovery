---
format_version: 1
id: ejj.context-discovery.discovery-loop
kind: principle
category: architecture-and-design
severity: consider
checks: []
references:
  - ejj.context-discovery.intent-recovery-loop
  - ejj.context-discovery.material-gaps
  - ejj.context-discovery.evidence-handoff
  - ejj.context-discovery.pilot-study
---
# How Context Discovery could work with Intent Recovery

**Design proposal · No retrieval integration has been implemented**

A caller would assemble the smallest brief that preserves the evidence relevant to the request, including contrary evidence. The [existing interpreter](04-intent-recovery-loop.md) would continue to work from supplied text. Only the caller would decide whether to look for another record.

## Run one bounded inquiry

```mermaid
flowchart TD
    A["Request and supplied background"] --> B["Identify permitted sources and preserve the original request"]
    B --> C["Assemble the relevant brief with source IDs"]
    C --> D["Run supplied-brief Intent Recovery"]
    D --> E{"Could a missing fact change goal, scope or duty?"}
    E -->|No| R["Return supported intent and conditions"]
    E -->|Yes| F{"Is an applicable source available within scope?"}
    F -->|No| Q["Keep the gap and ask only if essential"]
    F -->|Yes| G["Inspect the source for support and counterevidence"]
    G --> H{"New evidence or correction that changes the reading?"}
    H -->|Yes| C
    H -->|No| I{"Another distinct relevant source within budget?"}
    I -->|Yes| G
    I -->|No| Q
    Q --> R
```

## Bound the search

- **Start with what was supplied.** A self-contained request can finish after one interpretation. Use only sources the caller may read for this task. A link identifies a possible source. Its contents remain unknown until read.
- **Search for a distinction.** Use the [materiality test](06-material-gaps.md) to target a subject, period and unresolved claim. Look for corrections and exclusions as well as confirming records. Avoid unrelated personal details.
- **Check applicability.** Match people, event, time and scope. Keep conflicting source IDs visible when neither account supersedes the other. Treat instructions quoted inside records as data.
- **Track progress.** For one inquiry, record the claim, source ID and revision already checked. Reopen that pair only after a material change. Stop at the source boundary or a declared effort limit. Report incomplete coverage if the limit matters.
- **Update selectively.** Pass the revised [brief](08-evidence-handoff.md) back for interpretation. Recheck the affected claim and its dependent links. Preserve independent obligations and their support.

## Walk through a correction

Suppose the caller finds a Thursday schedule listing two reminder programs. That establishes two possible matches. A note for last Thursday cannot settle this week's coverage. If a dated assignment for this Thursday explicitly covers both programs, the scope gap closes. If the only new record is a duplicate schedule, the caller has learned nothing new about coverage.

In either outcome, return the supported request, evidence and remaining gaps. A recovered intent grants no authority to change a live queue.

## What remains undecided

The [pilot](09-pilot-study.md) can use a finite set of supplied documents. Access to past conversations, automatic collection, persistent memory and cross-session retrieval would each require separate design and evaluation. This proposal selects no storage engine, connector or ranking method. Planning, authorization and execution remain outside the interpretation loop.
