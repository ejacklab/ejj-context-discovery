---
format_version: 1
id: ejj.context-discovery.objective-graph
kind: principle
category: architecture-and-design
severity: consider
checks: []
references:
  - ejj.context-discovery.practical-goal
  - ejj.context-discovery.intent-recovery-loop
  - ejj.context-discovery.evidence-handoff
---
# Why keep one objective graph?

**Intent Recovery baseline · Architecture**

A single request can serve several goals. Several requests can also serve the same goal. A directed graph lets each claim retain one identity and all its supporting relationships, even when a reviewer reads one path at a time.

## How the design evolved

| Stage | Contribution retained in the current design |
| --- | --- |
| 1 · WHAT, WHY and UNCERTAINTY | The accepted v0.1 format remains available for consumers of the earlier summary. |
| 2 · Goal-first reasoning | Establish the intended outcome before assigning a summary category. |
| 3 · First-principles investigation | Ask what practical need could remain after the requested activity succeeds. |
| 4 · Value-Focused Thinking (VFT) | Trace means to ends and distinguish the parts of an end. Support the links with evidence. |
| 5 · Decision Framing | Check the original problem, present conditions and whether apparently competing objectives can coexist. |
| 6 · Supplied Brief Integration | Interpret an action prompt together with named records, corrections and material conditions. |

## Read three kinds of link

This view uses the [illustrative bridge records](02-practical-goal.md). The labels identify which records support the relationship. The path through the crossing is an inference from R1 and R2.

```mermaid
flowchart TD
    B["Stronger steel bridge"] -->|helps · R1 and R2| C["Maintain a usable crossing"]
    C -->|helps · R2| H["Reach the hospital"]
    H -->|helps · R2| G["Villagers receive the care they need"]
    G -->|includes · R2| T["Treatment in time"]
    G -->|includes · R2| R["Reliable access to treatment"]
    D["Delay after arrival"] -->|challenges · R3| B
```

A `helps` link describes a contribution. An `includes` link describes part of success. A `challenges` link connects a counterexample to a request or means. The delay challenges the claim that the bridge is sufficient. It says nothing about the strength of the steel.

## What the representation experiment measured

The [structure comparison](https://github.com/ejacklab/ejj-intent-recovery/blob/ae81143adcc08cc6c4d2c0593c2fe85ae66f7463/docs/design/vft-structure-comparison.md) encoded and decoded the same annotated means–end networks. A pass required preservation of all node IDs and directed links.

| Networks preserved | Tree | Forest | Graph | Graph with tree or forest views |
| --- | ---: | ---: | ---: | ---: |
| Nonempty stages | 16/26 | 21/26 | 26/26 | 26/26 |
| Final nonempty cases | 7/14 | 10/14 | 14/14 | 14/14 |

These are overlapping views of the study. They measure preservation of annotated structure. They cannot establish whether a model inferred the right purpose or whether a reader prefers a particular view.

The [interpretation loop](04-intent-recovery-loop.md) checks the meaning of each path. The [handoff example](08-evidence-handoff.md) shows how claim IDs lead back to source text when a finding changes.
