---
format_version: 1
id: ejj.context-discovery.skill-architecture
kind: principle
category: architecture-and-design
severity: consider
checks: []
references:
  - ejj.context-discovery.codex-research
  - ejj.context-discovery.objective-graph
  - ejj.context-discovery.information-model
  - ejj.context-discovery.operating-flow
---
# Three skills for recovering intent in Codex

**1 of 3 · Proposed design v0.1 · 14 December 2026**

A user asks to skip a Thursday reminder. The notice explains the change of gate. A separate rule says to preserve recurring subscriptions. If nobody looks for that rule, the interpreter can produce a convincing graph that silently drops a binding constraint.

**Design decision for review** — Let Codex choose how to investigate. Give Discovery responsibility for collecting evidence, Evaluation responsibility for challenging its sufficiency, and Intent Recovery responsibility for explaining what the user wants. Use one case per request. The main Codex agent coordinates the calls.

The [Codex research](../../research/codex-discovery.md) found a missing rule in a lexical search experiment. It did not measure how often native agents miss rules or how much a second reviewer helps. The review boundaries below are proposals to test.

## Who owns what?

| Skill | Receives | Owns and returns | Boundary |
| --- | --- | --- | --- |
| **EJJ Context Discovery** · proposed | Original words, user-supplied records, permitted sources, effort limits and any specific deficiency | A short list of information needs, source text, references, unsuccessful checks and known limitations | May investigate and identify competing readings. Cannot decide the user's priority or certify its own coverage. |
| **EJJ Context Evaluation** · proposed | Original request, permitted source locations, current case and, on final review, the graph | A decision bound to the current revision, independent source checks, an omission challenge and the smallest corrective task when needed | May inspect originals. Returns missing evidence to Discovery and faulty interpretation to Recovery. Cannot insert its own conclusion into either record. |
| **EJJ Intent Recovery** · existing | Only the supplied brief with the original request and any named context and evidence | The Value-Focused Thinking (VFT) graph of requests, goals, limits, gaps and conditions, plus at most one essential question inside it | Uses the supplied record. Never searches, decides permissions, selects a solution or executes the user's underlying task. |

The **main Codex agent** holds the original request, enforces source boundaries and budgets, assembles each version and delivers the result. Coordination is part of the invocation. No fourth skill, long-lived process or shared database is required.

## How the three skills interact

```mermaid
flowchart TD
    U["User request and supplied records"] --> M["Codex fixes the case and permitted sources"]
    M --> D["Discovery builds a brief"]
    D --> E["Evaluation checks coverage against originals"]
    E -->|DISCOVER| D
    E -->|FORWARD| I["Intent Recovery interprets only the brief"]
    I --> A["Evaluation checks graph against the brief"]
    A -->|DISCOVER · missing source| D
    A -->|REVISE · evidence already present| I
    A -->|RELEASE or LIMITED| R["Deliver supported graph and applicable limits"]
    A -->|ASK| Q["Deliver common findings and one essential question"]
    E -->|STOP| S["Report why review could not finish"]
    A -->|STOP| S
```

Every backward arrow spends one shared return allowance. Every new external lookup consumes a separate lookup allowance. Empty allowances prevent further work of that kind. They cannot confer approval. The [operating flow](03-operating-flow.md) gives exact routing rules.

### Why use the evaluator twice?

**Before interpretation**, the reviewer asks what evidence could be missing even if every included passage is correct. In the reminder case, the reviewer can check the permitted desk rules for an exception policy. A graph cannot cite a record that never reached it.

**After interpretation**, the reviewer compares the graph with the same sources. If the rule was supplied but the graph drops the subscription constraint, return the graph to Intent Recovery for REVISE. Searching for the same rule again wastes a round.

Use the same evaluator role at both points. A separate reviewer may be reused for a case if it has never produced the brief or graph. Independence here means separate assignment and access to originals. Shared model biases remain possible.

## How much work does each case need?

| Situation | Proposed behavior |
| --- | --- |
| Self-contained request | Discovery uses the request as the brief. No additional search or research subagent. Both evaluations can be short. |
| Several independent source groups | The main agent may split collection by source or unresolved distinction. Each worker has a bounded assignment. Merge by source identity, never by majority vote. |
| A single missing fact | Follow only the evidence that could change that finding. Reuse unaffected records. |
| User wants only the existing interpreter | Invoke Intent Recovery directly on supplied material. Describe this as supplied-brief interpretation. No independent discovery assurance is implied. |
| Independent reviewer unavailable | Preserve the candidate and report the review as incomplete. If offering a self-checked reading, label it provisional. Never label it independently reviewed. |

A skill describes behavior. It does not guarantee that Codex launched a separate agent. For an independent check, use a fresh assignment with the original request, allowed source list, budget and rubric. Ask the reviewer to identify likely omissions before showing the producer's proposed findings. Then provide the candidate and original records for comparison. Keep the producer's self-rating out of that assignment.

## Which structure fits each job?

| Question | Representation | Example |
| --- | --- | --- |
| Which evidence has been inspected? | Ordered source catalog with stable IDs | One desk rule can be cited by several claims. |
| What must still be learned? | Checklist of questions linked to source IDs | The applicable program is open even though the date is clear. |
| What is the next permitted action? | Finite decision table | Route an omitted source to Discovery and an omitted graph constraint to Recovery. |
| How do actions, outcomes and obligations relate? | One directed [objective graph](../03-objective-graph.md) owned by Intent Recovery | One crossing can help multiple goals. A goal can include several success conditions. |
| How should a human inspect the answer? | Derived tree for one goal or forest for several goals | Expand a shared branch once, then link back by ID. Keep cycles and contrary evidence visible. |

A tree view cannot replace the graph when two goals share a means. A graph traversal cannot establish whether the sources are sufficient. Keep each representation focused on its job.

## What would justify more machinery?

Start with working files, supplied conversation and uploads, and permitted Git records. The initial design has no required vector index, retrieval model, persistent memory or fixed team size. Consider adding a capability only after identifying a repeatable failure that the existing Codex workflow cannot address. A source outside the access boundary remains unavailable regardless of ranking method.

**Continue** to [2 · Information model](02-information-model.md) and [3 · Operating flow](03-operating-flow.md).
