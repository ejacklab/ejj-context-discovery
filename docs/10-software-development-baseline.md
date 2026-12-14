---
format_version: 1
id: ejj.context-discovery.software-development-baseline
kind: principle
category: architecture-and-design
severity: consider
checks: []
references:
  - ejj.context-discovery.operating-flow
  - ejj.context-discovery.discovery-loop
---
# Context Discovery for everyday software development

**Owner use case and draft baseline · 15 December 2026 · For design review**

EJ uses ChatGPT Work and Codex to continue software projects across requests. A short message often makes sense because the engineer already knows the project goal, the requirement under discussion, the last few exchanges and the relevant code. How cheaply can an agent reconstruct enough of that working context to give Intent Recovery reliable evidence?

This document records the owner's working method and proposes a testable version of it. The levels, stopping rules and measurements below are proposals. They do not change the [current specifications](../README.md) or authorize implementation.

## 1. Scope and boundaries

The typical case is an ongoing engineering task in a known project. The project goal changes slowly. The active requirement can change within a conversation. The current request may narrow, correct or replace either assumption.

| Working context | What the engineer needs to establish |
| --- | --- |
| Current request | Exact words, requested action, exclusions and references such as “this” |
| Project goal | What the project is intended to accomplish |
| Active requirements | Which behavior, constraints and acceptance conditions matter now |
| Recent exchanges | What was discussed, corrected, proposed, rejected or approved |
| Relevant codebase | What the selected branch actually contains, including applicable tests and documentation |

These are starting points. A self-contained question may need no repository read. A new task may have no prior requirement. A change of topic can make the last messages irrelevant. Do not manufacture missing history or silently bind a new request to the previous task.

Discovery supplies evidence. Evaluation checks coverage and fidelity. Intent Recovery interprets the reviewed input. Planning, implementation, impact analysis and general research are outside this baseline. Finding evidence of a proposed action does not grant permission to perform it.

## 2. Limits and practical challenges

| Challenge | Consequence for discovery |
| --- | --- |
| Work and Codex may expose different conversations, files, tools and permissions | Record what is actually accessible. Distinguish an unavailable source from a searched source with no match. |
| Long chats and large repositories compete for time and context space | Start with a small recent window and targeted passages. Preserve decisive qualifications even when summarizing. |
| An earlier decision can remain binding after it drops out of the recent window | Follow a specific reference or conflict back to the applicable decision. Keep proposals separate from approvals. |
| Requirements, documentation, tests and implementation can disagree | Check branch, revision and applicability. Preserve intended and observed behavior separately. |
| A plausible interpretation can hide a second duty or alternative | Check for a condition, exclusion or independent obligation that would change the reading. |
| A useful source may be expensive or unavailable | Prefer retained evidence, then the most direct permitted source for the named gap. Record failed attempts. |

No universal message count, depth, latency target or token allowance has been agreed. For comparisons, declare the recent window, allowed sources, maximum depth, lookup and return budgets before running cases. Record time and token limits where enforceable. The existing pilot's four lookups and two returns are examples.

## 3. Draft baseline algorithm

The owner's baseline is to connect the request to the project goal and active requirements using recent conversation and the codebase. The following three levels make that approach repeatable for review. They describe search distance. A lookup budget separately limits work at each distance across the whole inquiry.

| Level | Scope | Example |
| --- | --- | --- |
| L0 · Supplied context | Read the request and recent relevant turns. Recover the goal and active requirements where already available. | Resolve “that rule” from the preceding exchange. |
| L1 · Direct project evidence | Check the most relevant project or task record, implementation, test or design section. | Compare the termination requirement with the named routing function. |
| L2 · Targeted follow-up | Follow a concrete dependency, earlier decision, issue or commit that could change the reading. | Check whether an older approval covered a merge. |

1. Preserve the current request verbatim. Separate explicit instructions from tentative links to earlier work.
2. At L0, identify the goal, active requirement and recent decisions relevant to this request. Mark any consequential ambiguity.
3. Ask what missing or contrary fact could change the goal, scope, duty, permitted action or valid choice. For a claim about current code, require direct evidence or mark it unverified.
4. If a material question remains, name the specific source and what finding would change the brief. Prefer the closest applicable original. Skip unrelated levels and reads.
5. Read within the agreed bounds. Record the source, revision, relevant passage and outcome. Reconcile corrections and preserve unresolved conflicts. Reassess the question after each read.
6. Stop collecting when sufficient, blocked or out of allowance. Hand the evidence and any gaps to coverage review. Never repeat an unchanged search.

```mermaid
flowchart TD
    A["Request and recent context"] --> B["Identify goal, active requirement and decisions"]
    B --> C{"What material question remains?"}
    C -->|None| D["Submit brief for coverage review"]
    C -->|Named gap| E{"Distinct permitted check within limits?"}
    E -->|Yes| F["Inspect source and reconcile evidence"]
    F --> C
    E -->|No| G["Record gap and reason for stopping"]
    G --> D
```

## 4. What stopping means

Stopping collection ends one search pass. The coordinator still applies the [phase-specific routing rules](integrity/07-operations.md) and [review requirements](integrity/README.md).

| Situation | Expected handling |
| --- | --- |
| No material gap remains | Coverage may FORWARD the reviewed input. Only a successful final audit can RELEASE the interpretation. |
| A specific lead remains but cannot be checked | Preserve the limitation. A faithful brief can proceed. Final review can return LIMITED or ASK if only the user can resolve an essential choice. |
| A known applicable duty was omitted | DISCOVER to repair it, or STOP if repair is impossible. Do not downgrade a known error to uncertainty. |
| The brief is adequate but the interpretation is wrong | REVISE against the same input if a return remains. Otherwise STOP. |
| Required independent review is unavailable | STOP and explain the review limitation. |

Keep source locations, failed attempts, scope limits and review history with the coordinator. Send only the reviewed input to Intent Recovery. A changed passage requires fresh review. A new version alone does not justify another search.

## 5. Worked example

**Request** — “Review the termination logic and explain it with a diagram.”

- **L0** — The project is EJJ Context Discovery. The active concern is when discovery continues or ends. The request authorizes explanation and review.
- **L1** — Compare the [discovery loop](07-discovery-loop.md), [operating flow](design/03-operating-flow.md), [phase rules](integrity/07-operations.md) and [routing simulation](../review/integrity/operations.py). Distinguish the end of collection from the end of review.
- **L2 only if needed** — If a design route and simulator disagree, inspect the corresponding test or decision record. Name the unresolved discrepancy if it cannot be settled.
- **Stop** — Once the routes and limitations can be explained with evidence, unrelated project history adds no value. The simulator takes an omission flag as input. Its routing behavior alone cannot establish that a live agent detects omissions.

## 6. How to compare improvements

Before changing the design, freeze representative requests, source snapshots, permitted access, expected evidence, unacceptable omissions and valid stopping outcomes. Include short follow-ups, task switches, older binding decisions, conflicting code and requirements, inaccessible sources, ambiguous approval and exhausted budgets. Run matched cases in Work and Codex separately where available.

| Measure | Record per case |
| --- | --- |
| Accuracy | Required facts recovered out of those expected, critical omissions, unsupported claims and lost alternatives |
| Relevance | Unrelated passages collected and unnecessary searches after sufficient evidence was available |
| Termination | Correct route, premature stops, avoidable questions and repeated attempts |
| Cost and speed | Wall time, tool calls, lookups, corrective returns and tokens where observable |

Use source IDs and expected decisions for deterministic checks. Have a human adjudicate ambiguous meanings against the original passages. Report missing measurements explicitly. Compare the baseline and proposed changes on identical inputs and limits. Report regressions separately so faster averages cannot hide a missed binding duty.

## 7. Questions for the design review

- Which parts of the current design help this everyday workflow, and which add work without improving the evidence?
- How does the agent select the first source, challenge its initial reading and recognize a missing duty before the router receives a flag?
- Can the same rules handle a short follow-up and a fresh Codex session with no chat history?
- Where do the overview, detailed workflow, schemas, simulations and review evidence disagree? Which claims remain untested?

The first deliverable is a whole-design review with evidence and priorities. Decisions about redesign, implementation and acceptance thresholds follow that review.
