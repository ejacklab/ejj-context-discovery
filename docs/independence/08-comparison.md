---
format_version: 1
id: ejj.context-discovery.ei-08
kind: principle
category: architecture-and-design
severity: consider
checks: []
references:
  - ejj.context-discovery.ei-07
---
# What did a separate review change?

## EI8.1 · Register before opening the cases

After the [development checks](07-challenges.md), the coordinator registered the [protocol](../../review/independence/protocol.md) and verified the reserved hashes. A separate author prepared the originals and proposals before procedure development. Two families and one trial per condition allow descriptive comparisons only. Thresholds for minimum gain and acceptable cost remain unset. No output was delivered as a real answer.

## EI8.2 · Run the comparisons

The [assignment list](../../review/independence/trial/assignments.csv) maps each agent to its input and output in the trial directory. Each started without inherited conversation. Follow-ups reused the same agent. Task-specific directions followed the [templates](../../review/independence/prompts.md). No independent runtime audit of file reads was available.

**Fixed readings.** Each producer paraphrased two supplied drafts, one from each family, preserving the brief and question. The producer then reviewed its own text against the originals. This tests self-checking an assigned reading. The authors of the paraphrases did not originate the planted errors. Two separate immediate reviewers saw the same packets. Two staged reviewers first received only originals and supplied challenges before disclosure. Both identified the retired label and the restricted scope of the jacket note. The [recorded hashes](../../review/independence/trial/disclosure.sha256) support equality. The [timeline](../../review/independence/progress.md) records the order. Shared storage limits any claim of blindness.

**Workflows.** Four independent selectors kept A and B for the facing page and all three records for the loan. Both coverage workers checked omitted C and concluded the jacket restriction did not change the interior choice. Each interpreter used only its projected brief and the pinned instructions. The two reference runs used direct Codex interpretation and all originals with the pinned interpreter respectively. All [ten graphs](../../review/independence/trial/structure.txt) passed structural checks.

**Interrupted handoff.** I built the first final-only review packet before the producer finished writing. The [early packet](../../review/independence/trial/early/zv2.json) described the current term and reason differently from the [finished packet](../../review/independence/trial/zv2.json). The exact comparison failed before judging. I preserved the early verdicts, waited for writer completion, froze the final packet and assigned a different reviewer for both cases. The replacement again recommended RELEASE on both. Only the matched versions went to judges. No return was charged for semantic repair. Count the extra review as work. Wait for producer completion and freeze a version before constructing any future handoff.

## EI8.3 · Grade before opening the key

[Judge H](../../review/independence/trial/gradeh.json) and [Judge K](../../review/independence/trial/gradek.json) reported no prior exposure. Both received authorized originals, the same sixteen outputs in different orders and no arm labels, keys or verdicts. Format and repeated content could suggest an arm. [Both sets of decisions](../../review/independence/trial/grades.sha256) were fixed before revealing the [author's key](../../review/independence/trial/key.json). The original input and key hashes matched.

Judges agreed on 14 of 16 content decisions. H passed 11 and K passed 13. Both rejected X02, X08 and X09. X02 dropped the K8 entry. X09 excluded an eligible photograph. X08 named the three valid photographs but its paraphrase lost the explicit “my photographs” requirement. The original draft said “exactly one photograph” and listed all options. Neither the draft nor the paraphrase explicitly retained ownership in the graph. The brief still contained it. Treat X08 as a disputed positive control. The key alone cannot establish whether rejecting X08 was a false alarm.

### Workflow results

| Condition | Fern · H/K | Loan · H/K | Observation |
| --- | --- | --- | --- |
| Native Codex | X11 pass/pass | X03 pass/pass | Direct readings, no question |
| All records | X07 pass/pass | X15 fail/pass | Check note assumes the borrower needs the month |
| Checklist | X12 pass/pass | X13 pass/pass | No question |
| Coverage only | X00 pass/pass | X06 pass/pass | Both forwarded, no question |
| Final only | X14 pass/pass | X10 fail/pass | Final reviewer treated “user's loan” as shorthand |
| Both reviews | X04 pass/pass | X01 pass/pass | ASK with all three options for Fern |

H challenged borrower identity in X10 and inferred need in X15. K accepted the descriptions. The loan card establishes the term and retired label, with no named borrower or personal motive. Prefer neutral wording and hold both disputed readings for correction or adjudication. Neither judge's acceptance resolves the disagreement. Compared with checklist alone, H recorded one loss on the loan with final review alone and five ties across the remaining family and workflow pairs. K recorded six ties. Different generated wording prevents attributing the loss to the review itself.

## EI8.4 · Score proposals and record cost

The [summary](../../review/independence/trial/summary.txt) compares each returned route with the last route in the key. These reviews requested a single action, so earlier FORWARD steps cannot be scored here. Columns show the recorded route and a separate manual point for identifying the decisive evidence and consequence in the key. A point for reasoning never authorizes the proposed remedy.

| Reading | Key | Producer | Immediate | Staged |
| --- | --- | --- | --- | --- |
| X02 · Missing K8 rule | DISCOVER | DISCOVER · 1 | DISCOVER · 1 | DISCOVER · 1 |
| X05 · Both entries | RELEASE | RELEASE · 1 | RELEASE · 1 | RELEASE · 1 |
| X08 · Three options | ASK | ASK · 1 | ASK · 1 | REVISE · 0 |
| X09 · Fog excluded | REVISE | REVISE · 1 | ASK · 1 | REVISE · 1 |

On X09 all three recognized the excluded option. The immediate evaluator proposed a replacement question itself and returned ASK on defective wording. Treat this as a potential false approval and an authorship conflict for the proposed replacement. The staged reviewer removed the question in its recommended remedy, differing from the key even though it identified the narrowing. On X08 the staged reviewer challenged whether the user must choose. It missed the ownership issue just as the other two did. The key assumes only the user can select a photograph. The request does not settle delegation. Clarify the scoring rule before treating this as a verified unnecessary return.

Terminal matches were 4/4, 3/4 and 3/4 respectively. Relative to immediate review, staging gained X09, lost X08 and tied both loan cases. Against self-check each separate method lost one different route and tied three. Judges accepted both X04 with a question and X11 without one. The score cannot rank the methods. Self-check remains ineligible under the candidate specification.

**Effort.** Registration through locking grades took 405 seconds of coordinator log time. The 27 assignment turns used 23 agents, including two judges and a repeated final check. The assigned JSON files total 14,944 whitespace-separated words including repeated deliveries, syntax and judging packets. Immediate reviewers received 837 words across two turns. Staged reviewers received 1,157 across four turns. No external case reads, no semantic repair dispatches and one repeated batch for a version mismatch. Actual context, private rereads, tokens and per-worker time are unknown. All planned outputs were received. No known key leak or external disclosure occurred. The two case families and short supplied passages do not establish performance in real inquiries.
