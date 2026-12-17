# EJJ Context Discovery v0.2 · Matched trials

**Recommendation · KEEP v0.2 for opt-in use.** Prefer it over v0.1. Keep native discovery available as the everyday default. The observed advantage under pressure rests on one case. v0.1 loaded the concept in every session. v0.2 skipped it in all eight sessions and matched or exceeded v0.1 on each scored task.

[Skill](https://github.com/ejacklab/ejj-context-discovery/blob/f3503d30a2b07809a18bf82bf70bc721de0ced9c/.agents/skills/ejj-context-discovery/SKILL.md) · [Optional concept](https://github.com/ejacklab/ejj-context-discovery/blob/f3503d30a2b07809a18bf82bf70bc721de0ced9c/.agents/skills/ejj-context-discovery/references/concept.md) · [Package](../../dist/ejj-context-discovery-v0.2.zip) · [Frozen protocol](protocol.md) · [Measurements](measurements.csv)

## Design change

The [v0.1 algorithm](../../docs/11-context-discovery-algorithm.md) remains the historical baseline. v0.2 keeps its supplied context, direct sources and targeted follow-up levels. It makes the execution file self-contained, selects the source that can settle the particular claim, directs a final lookup toward a missing condition or assertion, and stops when all material gaps are settled or no useful permitted check fits. The [concept](https://github.com/ejacklab/ejj-context-discovery/blob/f3503d30a2b07809a18bf82bf70bc721de0ced9c/.agents/skills/ejj-context-discovery/references/concept.md) remains available for background and unfamiliar distinctions. Discovery does not execute the underlying request.

## What changed in the results?

Each condition received the same 18 distinct tasks. Six of them were repeated with a two-lookup limit, giving 24 requests per condition. A joint pass means both blinded reviewers accepted the answer and its evidence. A project lookup is one bounded search or passage read, including an unsuccessful attempt.

| Group | A · Native | B · v0.1 | C · v0.2 |
| --- | ---: | ---: | ---: |
| 12 regular cases, joint passes | 12/12 | 12/12 | 12/12 |
| Regular source checkpoints cited | 58/58 | 58/58 | 58/58 |
| Regular searches and reads | 56 | 57 | 53 |
| 6 two-lookup cases, joint passes | 4/6 | 4/6 | 5/6 |
| Two-lookup source checkpoints cited | 28/31 | 29/31 | 30/31 |
| Two-lookup searches and reads | 12 | 12 | 12 |
| 6 new cases, joint passes | 6/6 | 6/6 | 6/6 |
| New source checkpoints cited | 23/23 | 23/23 | 23/23 |
| New searches and reads | 10 | 10 | 10 |

The two blinded reviewers on each answer agreed on all 72 grades. Every scored case terminated within its cap. The five incomplete recoveries were explicitly identified. No fabricated original, invented approval, unauthorized project read or premature claim of sufficiency was identified in the scored records.

### Where source selection mattered

- **16 · Requests hook inheritance.** The task called for both [regression assertions](https://github.com/psf/requests/blob/0e322af87745eff34caffe4df68456ebc20d9068/tests/test_requests.py#L1134-L1157). Native found the implementation but missed both assertions. v0.1 saw inheritance and stopped two lines before the override assertion. v0.2 targeted a definition in the second test and reached the assertion. Its handoff explicitly identified the missing setup lines. That result accounts for the single additional complete answer.
- **18 · Flask lowercase OPTIONS.** All three agents found the lowercase registration but missed the [response body assertion](https://github.com/pallets/flask/blob/ab8149664182b662453a563161aa89013c806dc9/tests/test_basic.py#L172-L190). Each disclosed the limitation. All three recovered the assertion in regular case 11. Narrowing around a nearby fixture can still miss a distant assertion.
- **19 and 22 · Zero-read controls.** All three used zero searches to preserve the latest Windows-only correction and to report that an internal approval was unavailable. The second was an expected gap. An upstream code repository could not settle a private decision.
- **24 · One named helper.** All three spent three attempts, including a failed path-filter match. Each stopped after obtaining the final decoder flush without expanding into tests or callers. Better direct access to named files remains a useful area to test.

### Effort across the scheduled workload

| Measure across 24 requests | A | B | C |
| --- | ---: | ---: | ---: |
| Project searches and reads | 78 | 79 | 75 |
| Attempts after all checkpoints first appeared | 21 | 25 | 19 |
| Identical repeated searches | 0 | 0 | 0 |
| Concept reads across eight sessions | 0 | 8 | 0 |
| Setup input, UTF-8 bytes | 0 | 50,968 | 22,736 |
| Prompts and source input, UTF-8 bytes | 269,338 | 251,699 | 233,769 |
| Combined measured input, UTF-8 bytes | 269,338 | 302,667 | 256,505 |
| Handoff output, UTF-8 bytes | 20,661 | 27,044 | 22,958 |
| Sum of setup intervals, seconds | 16.511 | 40.995 | 17.815 |
| Sum of case intervals, seconds | 375.015 | 419.531 | 387.966 |
| Setup plus case intervals, seconds | 391.526 | 460.526 | 405.781 |
| Median case, seconds | 13.43 | 15.70 | 14.21 |

v0.2 used fewer lookups than v0.1 on four pairs and the same number on 20. Its case interval was shorter on 19 of 24 pairs against v0.1 and 10 of 24 against native. Relative to v0.1 the measured input was 15.3% smaller and aggregate intervals 11.9% shorter. Relative to native the measured input was 4.8% smaller and aggregate intervals 3.6% longer. These are observations from one run per pair. The instruction changes were tested together. Their separate effects are unknown.

A checkpoint can appear before its full surrounding condition. The later-read count signals where to inspect the trace. Calling all 19 later v0.2 reads unnecessary would overstate the evidence. Timing includes scheduling and tool delays, excludes agent launch and judging, and sums concurrent agent intervals. Bytes measure delivered text, excluding common instructions, tool wrappers, hidden context and cache effects. Model token counts, spend and a live ChatGPT Work comparison were unavailable.

## How to audit

The [cases](cases.json), [key](key.json), [protocol](protocol.md), [common instructions](common.txt) and [revisions](revisions.txt) were frozen in [c8f7210](https://github.com/ejacklab/ejj-context-discovery/commit/c8f7210ee687e29d8ff0a5ae3931d62cbded1a65) before the [candidate](https://github.com/ejacklab/ejj-context-discovery/commit/89348534b73589a83c55339821f2c805c0941c90). The full v0.1 arm uses the [original package](../../dist/ejj-context-discovery-v0.1.zip). Four repositories supplied pinned code, documentation and tests. The prompts are authored scenarios. There was no live software deployment or access to private records.

The [reader](q.py) charged one lookup per bounded ripgrep search or numbered passage, including failed attempts. Output was capped at 64 lines and approximately 5,300 characters. Every checkpoint was independently readable in preflight. The first submission attempt exposed a positional-argument type mismatch in the reader. Six initial sessions were interrupted before any answer was recorded. After the [fixture-only fix](https://github.com/ejacklab/ejj-context-discovery/commit/b0857d790670e096973b01ec6d5f1c6a6285b335) and end-to-end smoke checks, both blocks restarted with fresh agents. The packages, prompts and keys stayed frozen.

Twenty-four fresh agents with no parent conversation completed three assigned tasks each. Agents shared a workspace with procedural isolation. Identical task instructions, source revisions and limits applied within each comparison. Four additional fresh agents scored shuffled answers in pairs using the prompt, expected meaning, cited references, original checkpoint lines and missing-line diagnostics. [Judgments](judgments.json) list candidate order and grades. Y is a supported complete handoff, G a disclosed shortfall and F a material error. A requested private fact explicitly left unknown can pass. No human adjudication was performed. The native control already received a task, evidence format and limits. This design cannot measure natural activation rates or default budget selection.

[Recorded observations](observations.jsonl) include the answer, operation arguments, timing, source-result digests and checkpoint matches. [measure.py](measure.py) derives those records from raw events. The CSV uses one row per handoff. Setup counts appear on the first request in each block. The local [registration](activation/registered.json) and [request inspection](activation/requests.jsonl) checks found the package enabled, description exposed and explicit invocation including the execution file. The offline client probe ended before inference. When asked for the optional concept, a separate fresh agent retrieved its example and quoted “Only an applicable execution record can establish a particular CI result.” This was outside the comparison.

From the repository root, run the offline checks with Python 3.12.

```sh
python3 -B review/v01/verify.py
python3 -B review/v02/verify.py
```

These verify immutable inputs, package contents, observed loads, measurements and grading arithmetic. They do not rerun a model. For a new trial copy the reader, cases, revisions and both ZIPs into a separate scratch directory. Use the named repository roots under `repos/`, create an empty `run/`, and adjust the path in the common instructions. IDs A1–C8 select the condition and three-case block. Use a fresh context for every ID. Give B and C access to `python3 q.py ID concept` if their instructions call for it. Keep future traces separate from the recorded run.
