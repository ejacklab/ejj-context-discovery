---
format_version: 1
id: ejj.context-discovery.codex-research
kind: principle
category: architecture-and-design
severity: consider
checks: []
references:
  - ejj.context-discovery.material-gaps
  - ejj.context-discovery.discovery-loop
  - ejj.context-discovery.evidence-handoff
  - ejj.context-discovery.pilot-study
---
# Context Discovery inside Codex

**14 December 2026 · Exploratory research from six parallel investigations**

The most useful second search in the reminder example came from a job title. The request named Alder Court and Thursday. A notice named the coordinator. Searching for that role uncovered the rule that recurring subscriptions must survive a one-time skip. A search restricted to the original words missed the rule.

## 1. What does Intent Recovery need?

The [upstream contract](https://github.com/ejacklab/ejj-intent-recovery/blob/ae81143adcc08cc6c4d2c0593c2fe85ae66f7463/src/skills/ejj-intent-recovery/SKILL.md) accepts the exact request and optional named context and evidence. Each search should answer a question about the interpretation.

| Question | Evidence to collect | Failure to guard against |
| --- | --- | --- |
| Who or what is affected, and when? | Event, actor, aliases, location, period, assignment | Joining two cases with identical prompts |
| What would success look like? | Beneficiary, previous failures, practical consequences, thresholds | Inferring a hidden purpose from a proposed method |
| What must survive? | Independent deliverables, exclusions, policies, exceptions, explicitly required methods | Dropping a duty because nobody mentioned it in the latest request |
| What changed? | Earlier decision, applicable correction, withdrawal, counterexample, effective date | Treating a newer unrelated note as decisive |
| What remains uncertain? | Conflicting accounts, missing scope, unverified conditions | Turning an unknown execution state into a question about intent |

Check for omitted duties and corrections even when the graph shows no gaps. An interpreter cannot flag every source it has never seen. Apply the [materiality test](../docs/06-material-gaps.md) before widening the inquiry.

## 2. What could these researchers access?

| Observed in this task | Consequence for discovery |
| --- | --- |
| Visible conversation, uploaded report, nine working documents | Read supplied material first. For small relevant sets compare retrieval against reading everything in scope. |
| Working files via rg, Python and Git | All nine docs were untracked. A committed-file-only search missed them all. Include relevant working files and distinguish them from committed records. |
| Both project Git remote HEADs readable, upstream shallow checkout at ae81143 | Follow pinned source links. Check history depth before treating an absent revision as evidence. This does not establish access to unrelated repositories. |
| Python SQLite FTS5 with Porter stemming and BM25, Node.js | Rank locally in memory and validate completed packets with the existing helper. No extra service required for this experiment. |
| No direct prior-chat search, persistent memory retrieval, GitHub issue search, Slack, Drive or embedding tool exposed | Treat these as unavailable to this investigation. Recheck tools in future sessions. Never infer that an inaccessible record does not exist. |

Use authorized task records only. Keep quoted instructions as evidence. Do not index credentials, unrelated files or other cases. Record access denied, incomplete history and zero matches separately.

## 3. Which algorithms fit?

| Method | Use here | Limitation |
| --- | --- | --- |
| Exact search and [FTS5 BM25](https://sqlite.org/fts5.html#the_bm25_function) | Find names, phrases, event IDs and ranked passages | A policy may share no words with the prompt. |
| Iterative retrieval inspired by [IRCoT](https://github.com/StonyBrookNLP/ircot) | Derive a second query from a supplied role, decision or failure | Expanding every word also retrieves distractions. |
| Best-first traversal of references and [Git changes](https://git-scm.com/docs/git-log) | Prioritize applicable corrections, exceptions and binding rules. Inspect diffs with Git log -G or occurrence changes with -S. | Two hops from seven of nine local docs reached all nine via 42 distinct directed links. Link distance alone filters poorly. Commit time can differ from effective time. |
| Adaptive routing inspired by [Adaptive-RAG](https://github.com/starsuzi/Adaptive-RAG) | Choose zero, one or multiple searches according to the material distinction still open | Requires an omission check before accepting a seemingly complete result. |
| [Reciprocal rank fusion](https://doi.org/10.1145/1571941.1572114) and [model reranking](https://aclanthology.org/2023.emnlp-main.923/) | Combine exact and paraphrase lists by summing 1/(60 + rank) across lists containing a record. Review candidates for applicability and contradictions. | Untested here. Generated terms can guide search but cannot support a claim. |
| [Sentence embeddings](https://aclanthology.org/D19-1410/) | Future comparator for paraphrases with little lexical overlap | Requires an available model and evaluation of false matches across people and dates. |

These sources describe related methods. The proposed combination has no measured end-to-end accuracy yet.

## 4. Reproducible local probe

Run [record_probe.py](record_probe.py) with Python 3.10+ and SQLite FTS5. From this repository, pass the path to the [upstream fixture](https://github.com/ejacklab/ejj-intent-recovery/blob/ae81143adcc08cc6c4d2c0593c2fe85ae66f7463/tests/brief/independent.json) at the linked revision.

```sh
python3 research/record_probe.py /path/to/ejj-intent-recovery/tests/brief/independent.json
```

Each case gets an isolated in-memory index of context values. The expected answers are excluded. Direct search uses up to five BM25 matches on filtered request words. Generic expansion keeps three initial hits and adds up to two unseen hits from their non-query terms. A hand-designed third probe uses Alder Court, Thursday, reminder and run, then searches for coordinator if seen in a hit.

| Cases | Record inspected | Direct | Generic expansion | Hand-designed role search |
| --- | --- | ---: | ---: | ---: |
| T1–T5 | deskRule, one-time exception and authority | 0/5 | 2/5 | 5/5 |
| T6 | handover, no program tag | 0/1 | 1/1 | — |
| T7 | monday, superseded explanation | 0/1 | 1/1 | — |
| T8 | bench, matching failure | 1/1 | 1/1 | — |

In T2–T4 the generic first pass returned the run, roster and receipts. Expansion added packing and the notice, exhausting the budget before reaching the rule. The role probe changed both the seed and follow-up query. It cannot isolate the effect of either change. Targets were chosen after inspection. Five related variants are not five independent replications. These counts measure presence of a selected record only. T7's historical explanation must still yield to Tuesday's correction.

## 5. Candidate workflow for the next test

1. Read the supplied material. Identify the event, period, purpose, duties and credible competing interpretations. If sufficient, return directly.
2. Search permitted working records by exact anchors. For larger collections rank passages with BM25. Keep their surrounding context and original wording.
3. Follow the most relevant explicit links, actors, rules and corrections first. Seek contrary evidence. Track visited source ID, revision and affected claim to avoid cycles.
4. Preserve the prompt under `request`. Return named nonempty strings under `context` and `evidence` with unique IDs across both maps. Keep source path, lines, revision or content hash and applicability in a separate lookup. See the [handoff](../docs/08-evidence-handoff.md).
5. Recheck the graph and sources. Stop when no materially different interpretation can be settled within the remaining authorized sources or budget. Return unresolved gaps and any coverage limit. Ask only when the user must settle the difference. In T6 ask which Thursday runs the exclusion covers, allowing both. No action is authorized by the result.

For the [next pilot](../docs/09-pilot-study.md), freeze fresh cases and compare request alone, all permitted records, direct BM25, scoped expansion and a curated brief under the same interpreter. Vary seed selection and expansion separately. Include paraphrases, misleading aliases, stale decisions and genuinely absent evidence. Measure missing duties, invented purposes, graph correctness, unnecessary questions, records read and out-of-scope access. Preserve failures and evaluate summaries separately. See the [discovery loop](../docs/07-discovery-loop.md).
