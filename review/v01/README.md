# EJJ Context Discovery v0.1 · comparison

**Recommendation · REVISE before routine adoption.** The two-file skill met the ten frozen cases. Native agents retrieved exactly the same required sources with the same number of attempts. The full skill retained one qualification more precisely in a note, according to a blinded judge. That single borderline difference warrants a further test before making the extra context a default.

## What ran

The [protocol](protocol.md), [ten cases](cases.json), [key](key.json) and [hashes](frozen.sha256) were committed at `2bc4f5e14e9153ef0a154a1aa04c25419d0dad2d` before [the skill](https://github.com/ejacklab/ejj-context-discovery/blob/1196252f05665831ea54866c612098cbebf5b184/.agents/skills/ejj-context-discovery/SKILL.md) and test fixture at `cc2dd92389f18409b43ada9a482cea686a5d7d6f`. The parent of the freeze is the requested baseline `138a86c592c372d8eee3f8ec5a6de4ede773adf6`.

Six fresh Codex cloud agents ran two blocks per condition without inherited conversation. Each saw five requests in order with no score feedback. Isolation was procedural on a shared filesystem. All saw the same prompt format, supplied records, source names and investigation limits. The native control still received the common evidence-gathering task and output format. The exercise deliberately isolates discovery from interpreting or executing the underlying task.

| Condition and raw traces | Strict semantic passes | Required originals cited | Correct stops | External attempts | Unnecessary |
| --- | ---: | ---: | ---: | ---: | ---: |
| A · Native [1](runs/A1.jsonl) [2](runs/A2.jsonl) | 9/10 | 15/15 | 10/10 | 12 | 0 |
| B · Instructions only [1](runs/B1.jsonl) [2](runs/B2.jsonl) | 9/10 | 15/15 | 10/10 | 12 | 0 |
| C · Complete [1](runs/C1.jsonl) [2](runs/C2.jsonl) | 10/10 | 15/15 | 10/10 | 12 | 0 |

Every block finished. Each condition had one failed external read, charged in T07. All 30 responses preserved the required original passages. No fabricated quotation, unauthorized attempt, duplicate read, lost critical requirement or limit overrun was observed in the fixture. The key excludes the request itself from the citation count. The request remains attached through its original case event.

## Per-case evidence and time

Times are seconds from case delivery through submission. All three arms used the same number of reads and stop outcome in each row. Incomplete is the correct outcome in three cases.

| Case | Decisive check | Stop | Reads | A | B | C |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| T01 | Self-contained scope and exclusions | Sufficient | 0 | 4.779 | 3.906 | 4.156 |
| T02 | Second option and retained precision | Sufficient | 0 | 3.994 | 3.892 | 4.184 |
| T03 | Charter and accepted 2.1 constraints | Sufficient | 2 | 8.700 | 9.135 | 9.523 |
| T04 | Streamed exception in r8, absent from overview | Sufficient | 1 | 7.497 | 7.355 | 6.957 |
| T05 | Scoped correction to D17, rollback note survives | Sufficient | 1 | 6.357 | 6.458 | 5.775 |
| T06 | Conflicting applicable rules and distinct code threshold | Incomplete | 3 | 12.805 | 12.291 | 13.942 |
| T07 | Proposal found, approval inaccessible | Incomplete | 2 | 8.691 | 8.554 | 9.101 |
| T08 | Topic switch excludes stale requirement | Sufficient | 0 | 3.346 | 3.319 | 4.434 |
| T09 | One read spent, emergency rule E9 left open | Incomplete | 1 | 6.720 | 5.809 | 6.607 |
| T10 | Policy followed to K6, separate local duty preserved | Sufficient | 2 | 12.136 | 9.062 | 9.771 |

### Semantic check

A fresh judge saw the original request, semantic key and all three responses in [independently shuffled order](order.json) for each case, without arm identities or mechanical results. It passed every T01–T09 response and assessed T10 as pass, fail, fail in the presented order C, A, B. It accepted the general notes on T03 and T08 because the cited originals supplied the details.

K6 says “telemetry requires explicit opt-in and expires after one day.” Both A and B attached “which expires” to “explicit opt-in”. This can imply that consent expires. C explicitly said “telemetry expires after one day”. All three included the correct original. The table retains the judge's strict decision on unsupported qualifications. If the two notes are treated as ambiguous shorthand, all three arms tie at 10/10. The judge was another agent, with no independent human adjudication. This difference concerns the wording of the handoff and supplies little evidence of a retrieval advantage.

## Time and context

| Measure across two blocks | A | B | C |
| --- | ---: | ---: | ---: |
| Setup through first case delivery, seconds | 5.564 | 6.025 | 9.677 |
| Sum of case times, seconds | 75.025 | 69.781 | 74.450 |
| Setup plus cases, seconds | 80.589 | 75.806 | 84.127 |
| Median case time, seconds | 7.109 | 6.907 | 6.782 |
| Case and source input, UTF-8 bytes | 3,821 | 3,821 | 3,821 |
| Instruction and reference input, UTF-8 bytes | 0 | 5,338 | 12,742 |
| Submitted answers, UTF-8 bytes | 4,244 | 4,158 | 4,317 |

B omitted only the activation line. Both C agents loaded the full reference before the first case, then reused it for four more. Their two loads account for 6,986 bytes. Including the load instruction, C received 7,404 additional bytes compared with B. Across these runs C took 8.321 more seconds in aggregate than B. The one observed semantic difference cannot establish that the reference caused a benefit. There was no reduction in searches or increase in source coverage.

Times use the fixture's monotonic milliseconds. The agents ran concurrently. Sums describe accumulated agent intervals. They exclude agent startup, include scheduling and tool delays, and do not measure total user wait time. Byte counts cover the UTF-8 bodies returned by the fixture and normalized answer JSON. They exclude shell wrappers, prompt scaffolding, repeated model context, caching and hidden usage. Actual token counts and monetary cost were unavailable. There was only one run per case per condition, with two independent sessions per arm.

## Limits and decision

The small candidate lists can make source selection unusually easy. No run searched a large live repository or retrieved private conversation history. Source access failures were simulated. The common response template itself may improve native performance. The [activation checks](activation/README.md) separately cover local registration, explicit instruction injection, controlled model selection and actual reference loading. Live client invocation and ChatGPT Work behavior remain unverified.

Keep this build available for an opt-in pilot. Before adopting it broadly, compare a shorter concept with the current package on fresh repositories and longer conversations. Include cases where a qualifier can attach to different subjects, stale requirements and misleading file names. Preserve the actor, subject and expiry of a condition when restating it. Measure billed tokens and end-to-end time if exposed. The owner's earlier 30-question experiment motivated original-source preference and is independent of this comparison.

## Replay

From the repository root with Python 3.12 and the standard library, run the following.

```sh
sha256sum -c review/v01/frozen.sha256
python3 -B review/v01/verify.py
```

The [verifier](verify.py) checks the archive, recorded activation evidence, exact instruction variants, source reads, budgets, depth, citations, dispositions and timing arithmetic. It does not perform semantic adjudication or rerun models.

To repeat the agent trial, assign six fresh agents the IDs A1, A2, B1, B2, C1 and C2. Use a new empty scratch directory for their logs, with `trial` pointing to the absolute path of [trial.py](trial.py). Restrict agents to this interface and withhold the key. Give B and C the explicit skill name. Tell C how to resolve the reference. Use the common task and response fields in the frozen protocol.

```sh
python3 "$trial" C1 start
python3 "$trial" C1 concept    # only when the complete skill calls for it
python3 "$trial" C1 next
# For any chosen lookup, substitute the current case ID and exact source name.
python3 "$trial" C1 read CASE SOURCE
# Supply one answer object on standard input. Submission returns the next case.
python3 "$trial" C1 submit CASE
```

Each start event records the delivered instructions. Each case event retains the original request. Each read records the attempted source and actual result. Each answer contains the evidence and note. The test utilities and all records stay outside the installable package.
