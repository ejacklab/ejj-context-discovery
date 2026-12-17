---
format_version: 1
id: ejj.context-discovery.overview
kind: principle
category: architecture-and-design
severity: consider
checks: []
references:
  - ejj.context-discovery.practical-goal
  - ejj.context-discovery.objective-graph
  - ejj.context-discovery.intent-recovery-loop
  - ejj.context-discovery.verification
  - ejj.context-discovery.material-gaps
  - ejj.context-discovery.discovery-loop
  - ejj.context-discovery.evidence-handoff
  - ejj.context-discovery.pilot-study
  - ejj.context-discovery.skill-architecture
  - ejj.context-discovery.information-requirements-plan
  - ejj.context-discovery.requirements-results
  - ejj.context-discovery.schema-integrity-plan
  - ejj.context-discovery.integrity-results
  - ejj.context-discovery.evaluator-independence-plan
  - ejj.context-discovery.independence-results
---
# EJJ Context Discovery

**Project brief · 14 December 2026**

A village chief asks for a stronger steel bridge. Which record, if any, connects that request to timely medical care? **Context Discovery** would locate the evidence needed to answer that question. **Intent Recovery** interprets what the available evidence supports. Without a link to medical care, the chief's purpose stays open.

## Where the work stands

| Capability | Status | What a caller can rely on |
| --- | --- | --- |
| EJJ Intent Recovery | Implemented, evaluated and merged in its own repository | Supply the request and relevant background. The skill returns an evidence graph and can produce a v0.1 summary. |
| EJJ Context Discovery | Proposed research in this repository | These documents describe when to seek evidence, how to pass it on and how to test the idea. No retrieval service is implemented here. |

The first research question is whether selecting relevant records improves the recovered goal, scope or obligations compared with sending the request alone. A useful result can also be a precise account of what the available records cannot establish.

## Three-skill design for Codex

Start with the [proposed architecture](design/01-skill-architecture.md) for Context Discovery, Context Evaluation and Intent Recovery. It links to the information model, draft JSON Schema, operating flow and worked examples. The proposal keeps the existing interpreter unchanged.

The [nine-wave information requirements plan](plans/information-requirements.md) lists the work needed to define and test which facts the three skills should collect, preserve or leave open.

The [information requirements](requirements/README.md) are accepted as a candidate specification. Use the minimum checklist first and the detailed requirements as supporting guidance.

The [nine-wave schema and evidence integrity plan](plans/schema-evidence-integrity.md) has been executed. The owner accepted [Schema and Evidence Integrity v0.2](integrity/README.md) as a candidate specification. Independent semantic review is mandatory before sending a clarification question or releasing a graph.

The [nine-wave evaluator independence plan](plans/evaluator-independence.md) has been executed. The [results and audit](independence/README.md) document an inconsistent verdict, a corrected review handoff and the limits of the timing comparison.

## Reading guide

| Document | Question it answers |
| --- | --- |
| [02 · Practical goal](02-practical-goal.md) | What would a stronger bridge actually achieve? |
| [03 · Objective graph](03-objective-graph.md) | Why preserve one graph when several goals share a means? |
| [04 · Intent Recovery loop](04-intent-recovery-loop.md) | How does the skill reason from a supplied brief? |
| [05 · Verification](05-verification.md) | What passed, where did the summary fail and how far do the results extend? |
| [06 · Material gaps](06-material-gaps.md) | Which unknowns justify looking for more context? |
| [07 · Discovery loop](07-discovery-loop.md) | Where could a caller look, and when should it stop? |
| [08 · Evidence handoff](08-evidence-handoff.md) | What can the existing skill accept and return? |
| [09 · Pilot study](09-pilot-study.md) | How could a study distinguish retrieval errors from interpretation errors? |

## Source and scope

This set develops the *EJJ Intent Recovery — Project Status Report* dated 14 December 2026. The baseline is [ejacklab/ejj-intent-recovery at `ae81143`](https://github.com/ejacklab/ejj-intent-recovery/tree/ae81143adcc08cc6c4d2c0593c2fe85ae66f7463). Its [release notes](https://github.com/ejacklab/ejj-intent-recovery/blob/ae81143adcc08cc6c4d2c0593c2fe85ae66f7463/docs/releases/supplied-brief.md) define the boundary of the implemented skill.

Documents 02–05 describe that baseline. Documents 06–09 distinguish existing behavior from proposals for this repository. The report recommends Context Discovery as the next phase. It leaves the choice of sources, storage, search method and acceptance criteria open.
