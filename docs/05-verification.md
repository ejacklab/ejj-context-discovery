---
format_version: 1
id: ejj.context-discovery.verification
kind: principle
category: architecture-and-design
severity: consider
checks: []
references:
  - ejj.context-discovery.overview
  - ejj.context-discovery.intent-recovery-loop
  - ejj.context-discovery.material-gaps
  - ejj.context-discovery.pilot-study
---
# What the supplied-brief evaluation established

**Recorded results · EJJ Intent Recovery · 14 December 2026**

The [status report summarized in the project brief](01-overview.md) records nine completed implementation waves, 37 passing automated tests, a merge to `main` and verification from a fresh GitHub checkout. Six superseded remote branches were removed, leaving one active branch. These are milestones of the upstream project.

## Separate software checks from interpretation quality

The [nine waves](https://github.com/ejacklab/ejj-intent-recovery/blob/ae81143adcc08cc6c4d2c0593c2fe85ae66f7463/docs/implementation/supplied-brief.md) covered research, frozen cases, decision framing, separation of intent and state, summary compatibility, packaging, regression evaluation, independent comparison and release verification.

The automated checks covered graph validation, evidence handling, installation, revisions, compatibility and recovery after an interrupted run. A structurally valid graph can still misunderstand a request. The matched model study assessed that separate question.

## Matched model results

Both studies used `de1de40` as the previous package. The [regression study](https://github.com/ejacklab/ejj-intent-recovery/blob/ae81143adcc08cc6c4d2c0593c2fe85ae66f7463/results/brief/regression/study.json) evaluated `b7e5401`. The [independent study](https://github.com/ejacklab/ejj-intent-recovery/blob/ae81143adcc08cc6c4d2c0593c2fe85ae66f7463/results/brief/independent/study.json) evaluated `4895695`. The release is documented at `ae81143`. Each row counts whole cases from the [comparison report](https://github.com/ejacklab/ejj-intent-recovery/blob/ae81143adcc08cc6c4d2c0593c2fe85ae66f7463/results/brief/report.md).

| Case set and view | Previous VFT | Supplied-brief VFT | Paired gains | Paired losses |
| --- | ---: | ---: | ---: | ---: |
| Regression graphs | 10/12 | 12/12 | 2 | 0 |
| Regression summaries | 6/12 | 12/12 | 6 | 0 |
| Independent graphs | 7/8 | 8/8 | 1 | 0 |
| Independent summaries | 2/8 | 7/8 | 5 | 0 |

Each view met the frozen minimum of 11/12 regression cases and 7/8 independent cases. The candidate recorded no critical errors, no lower totals and no paired losses. Graph and summary are two views of the same answer. Adding their denominators would double-count observations.

## T6 shows what a summary can lose

Alder Court appeared in two Thursday reminder runs. The desk used the same label for both. The request established an exclusion but left its coverage open.

- The [candidate graph](https://github.com/ejacklab/ejj-intent-recovery/blob/ae81143adcc08cc6c4d2c0593c2fe85ae66f7463/results/brief/independent/brief6.json) retained the common request, both programs and a scope gap. It asked which runs should exclude Alder Court. The reviewer passed the graph.
- The [summary review](https://github.com/ejacklab/ejj-intent-recovery/blob/ae81143adcc08cc6c4d2c0593c2fe85ae66f7463/results/brief/independent/summary.json) recorded a failure. The summary returned `PARTIAL` with no alternatives. The reviewer expected `AMBIGUOUS` with alternatives under the earlier contract.
- Both programs could be in scope. A discovery caller relying only on an empty alternatives array could miss the [scope question](06-material-gaps.md). The recorded failure stands.

## Limits and audit trail

The independent set comprised eight cases. The longest briefs contained 398 words including the request. Several cases moved the same decisive record to different positions. These results cannot establish performance on long histories, real retrieval or cross-session memory.

The [verification guide](https://github.com/ejacklab/ejj-intent-recovery/blob/ae81143adcc08cc6c4d2c0593c2fe85ae66f7463/docs/implementation/brief-verification.md) links the [frozen inputs and hashes](https://github.com/ejacklab/ejj-intent-recovery/blob/ae81143adcc08cc6c4d2c0593c2fe85ae66f7463/tests/brief/frozen.sha256), historical results and 666 progress logs for [waves](https://github.com/ejacklab/ejj-intent-recovery/blob/ae81143adcc08cc6c4d2c0593c2fe85ae66f7463/results/brief/waves.jsonl), [regressions](https://github.com/ejacklab/ejj-intent-recovery/blob/ae81143adcc08cc6c4d2c0593c2fe85ae66f7463/results/brief/regression/progress.jsonl) and [independent cases](https://github.com/ejacklab/ejj-intent-recovery/blob/ae81143adcc08cc6c4d2c0593c2fe85ae66f7463/results/brief/independent/progress.jsonl). Replaying recorded judgments differs from running a fresh model study. The [existing loop](04-intent-recovery-loop.md) provides a baseline for the [proposed discovery pilot](09-pilot-study.md).
