---
format_version: 1
id: ejj.context-discovery.intent-recovery-loop
kind: principle
category: architecture-and-design
severity: consider
checks: []
references:
  - ejj.context-discovery.practical-goal
  - ejj.context-discovery.objective-graph
  - ejj.context-discovery.verification
  - ejj.context-discovery.material-gaps
---
# How Intent Recovery reads a supplied brief

**Implemented behavior · Decision Framing and Value-Focused Thinking**

The skill starts with the user's words and any records supplied with them. A brief is sufficient when it establishes the intended result, scope and binding requirements. A short request can do that on its own. A long history can still omit the deciding fact.

## Frame, trace and verify

```mermaid
flowchart TD
    A["Preserve the request and supplied records"] --> B["Identify the people, period, original problem and current state"]
    B --> C["Describe success and independent obligations"]
    C --> D["Compare no new action with perfect completion"]
    D --> E["Trace supported objectives, means and limits"]
    E --> F["Check each claim, link and path against its sources"]
    F --> G{"New evidence or a material correction?"}
    G -->|Yes| B
    G -->|No| H["Separate missing intent from external conditions"]
    H --> I["Return the graph and any essential question"]
    I -.-> J["Optional v0.1 summary"]
```

1. **Match the situation.** Compare records about the same people, subject and period. Apply a correction only where it fits. Preserve credible disagreement if no record settles it.
2. **Test whether intervention matters.** Identify what still fails without action and what could fail after perfect completion. Preserve an explicit method or separate duty even if the broader goal is already met.
3. **Check whether goals can coexist.** Two activities at different times can use the same room. If the assignment's extent is unknown, keep the common task and an open scope. Use exclusive alternatives only when evidence establishes a choice.
4. **Build the [graph](03-objective-graph.md).** Cite support for each claim and relationship. Mark inferences and explain their basis. For every direct or indirect `helps` path ending at a goal, assess each distinct source–goal pair once. Record sufficiency and necessity separately as `yes`, `no` or `open`.
5. **Stop when evidence stops changing the result.** Repeating a possibility adds no support. A missing purpose can remain open. Ask one focused question when the user must settle a consequential difference.

## Three outcomes for the same conditional request

Suppose the brief requires readable captions and permits adjustment only if needed.

| Supplied facts | Finding |
| --- | --- |
| Readability is confirmed for tonight and there is no other duty. | No further adjustment is indicated. |
| Readability is confirmed and a signed report is due. | No adjustment is indicated. The report remains due. |
| Readability has yet to be checked. | The goal is clear. The need for adjustment remains unverified. |

The [bridge example](02-practical-goal.md) illustrates a different outcome where completion can still miss the goal. Both examples depend on the supplied evidence. The skill does not look up missing records.

## Read the output

The graph contains `nodes`, `edges`, `checks` and `question`. The optional v0.1 view projects WHAT, WHY and UNCERTAINTY. It can omit relationships and check notes. See the [T6 finding](05-verification.md) before using a summary to decide [which gaps matter](06-material-gaps.md).

Sources include the [runtime flow](https://github.com/ejacklab/ejj-intent-recovery/blob/ae81143adcc08cc6c4d2c0593c2fe85ae66f7463/docs/design/intent-recovery-process-flow.md), [algorithm](https://github.com/ejacklab/ejj-intent-recovery/blob/ae81143adcc08cc6c4d2c0593c2fe85ae66f7463/docs/design/vft-intent-loop.md) and [skill contract](https://github.com/ejacklab/ejj-intent-recovery/blob/ae81143adcc08cc6c4d2c0593c2fe85ae66f7463/src/skills/ejj-intent-recovery/SKILL.md).
