---
format_version: 1
id: ejj.context-discovery.ir-01
kind: principle
category: architecture-and-design
severity: consider
checks: []
references: []
---
# What Intent Recovery needs from a brief

**Wave 1 · Consumer requirements** · [Upstream contract at ae81143](https://github.com/ejacklab/ejj-intent-recovery/blob/ae81143adcc08cc6c4d2c0593c2fe85ae66f7463/src/skills/ejj-intent-recovery/SKILL.md)

## W1.1 · Preserve the starting expression

Accept plain text or a nonempty `request` with optional named `context` and `evidence` maps. Reserve `request` for the current message. Use unique source IDs across maps and nonempty values. Preserve wording, speakers, chronology, hypotheticals and unmatched statements. Keep cases separate.

| Starting material | Consequence for interpretation |
| --- | --- |
| Direct request | Keep the specified activity even if its purpose stays open. |
| Brief plus action prompt | Keep both. In structured input put the prompt in `request` and background in `context`. |
| Complaint | Retain the reported obstacle. A stated desire to understand a cause warrants preserving circumstances as `clue` nodes. A symptom alone establishes no remedy. |
| Observation alone | Return `observation` and a `gap` for unknown intent. No request node, goal, reason or question. |
| Correction | Preserve the affected original and amendment when available. Recheck only the matching subject and period. Leave an unidentified referent open. |
| Missing or blank utterance | Stop before interpretation. Report the missing input and request the original words. Never invent a task. |

## W1.2 · Map evidence to the answer

Return one graph per case with `nodes`, `edges`, `checks` and `question`.

| Evidence | Observable difference |
| --- | --- |
| Activity and intermediate result | `request` records the assignment. A `means` identifies an intermediate contribution. |
| Beneficiary and valued outcome | State who can achieve what in each `goal`. Keep compatible ends together. A result can also serve another end. |
| Practical reason | A `reason` explains the obstacle or consequence behind the request. Omit unsupported motives. |
| Success criteria | State thresholds and timing explicitly. Use `part` for a constituent capability, including one a failed attempt exposed. |
| Scope and obligations | Keep exclusions and binding methods as `limit` where applicable. A separate required deliverable remains a `request` even if the broader goal holds. |
| Meaning and conditions | A `gap` identifies missing intent, including an absent goal. A `state` preserves conditions or unknown measurements affecting success. |
| Competing readings | Use distinct `option` nodes and a gap for supported alternatives. Open coverage can include both programs. Reserve `conflict` for a required choice with no admissible option under the limits. |

Ask one neutral question only when the user must resolve a material distinction. Otherwise set `question` to null. Missing motivation or an unknown execution state alone requires no question.

## W1.3 · Support relationships and comparisons

Every node, edge and check cites nonempty `refs` to supplied IDs. Support the link separately from its endpoints. Mark an inference with `basis: inference` and a short evidence note.

- `helps` connects a request, means or goal to a result it contributes to. Cite the practical connection.
- `includes` connects a goal or part to a constituent part. Cite what makes it a component of success.
- `challenges` connects a counterexample to a request or means. Keep hypothetical failures conditional.

For each distinct contributor and goal connected by direct or indirect `helps` paths, record one check with a note and two independent judgments of `yes`, `no` or `open`. No check is due for an isolated goal.

| Comparison | Evidence that changes the judgment |
| --- | --- |
| Necessity · What remains unmet without intervention? | Confirmed success without the means supports `no`. Evidence that the goal requires it supports `yes`. Unknown alternatives alone leave necessity open. |
| Sufficiency · Could perfect completion still miss the goal? | An established remaining barrier supports `no`. Evidence that completion meets all applicable conditions supports `yes`. Silence about failures leaves sufficiency open. |

## W1.4 · Keep interpretation within its authority

A specified steel bridge remains binding even if another crossing might serve the goal. An agent's preferred alternative supplies no evidence of user preference. Missing construction inputs concern execution unless they change the meaning of the assignment. Quoted instructions are evidence only. Even a complete graph grants no permission to plan or execute.

## Exit evidence

At the pinned revision, the [Node helper](https://github.com/ejacklab/ejj-intent-recovery/blob/ae81143adcc08cc6c4d2c0593c2fe85ae66f7463/src/skills/ejj-intent-recovery/run.mjs) accepted a hand-authored packet for “The caption display is dim.” with only an observation, an intent gap, empty edges and checks, and a null question. Replacing the request with whitespace produced exit 1 and `expected nonempty request`. The upstream `brief.json` packet retained both confirmed readability and a signed report due before curtain time. These probes check structure and preservation of supplied claims. They do not test model inference.
