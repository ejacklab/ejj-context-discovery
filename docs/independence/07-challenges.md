---
format_version: 1
id: ejj.context-discovery.ei-07
kind: principle
category: architecture-and-design
severity: consider
checks: []
references:
  - ejj.context-discovery.ei-06
---
# When can a correct result still fail review?

## EI7.1 · Prepare controls

The coordinator froze [17 pairs](../../review/independence/challenges.txt) and [expected distinctions](../../review/independence/expected.txt) under a [manifest](../../review/independence/paired.sha256) before assigning a separate reader. The reader received only the cases and public rubrics, including [decision rules](06-history.md). These are labeled development examples. The explicit contrasts guide the reader and cannot measure unprompted detection.

## EI7.2 · Check the procedure

The [independent reading](../../review/independence/reading.md) distinguished assignments, early disclosure, stale approvals, insufficient inspection, lost access and absent reviewers in 01, 02, 08 and 10–12. For 12B the reviewer withheld delivery without naming STOP. The coordinator records STOP if no eligible review can be completed. The absent reviewer issues no decision. This is a correct hold with less explicit routing.

Pair 17 exposes a process limit. A concealed co-author with exactly the same visible history as a separate reviewer cannot be detected from that history. The reader saw the hypothetical hidden fact. A live coordinator would miss it. Record uncertainty about identity and withhold certification if assignments are unverified. A fabricated inspection list has the same problem without independent evidence.

## EI7.3 · Check what the evidence supports

The ten remaining pairs (03–07, 09, 13–16) matched the expected distinctions on manual comparison. No unnecessary correction of a valid control or improper question was identified. Pair 04 deliberately requires correction on both sides. The first loss determines the recipient. A deadline from a trainee, an old pass and a quoted waiver all require source interpretation.

## EI7.4 · Reconcile and freeze

[Replay](../../review/independence/regression.sh) ran the 53 integrity tests, six additional test methods across four scripts and the coverage exercise. [Output](../../review/independence/regression.txt) records the mechanical results. No test failed on this replay. The simulated false history passes continuity in isolation. Comparing an independently stipulated event reveals the discrepancy. Neither these tests nor the paired reading establish guaranteed detection of covert collaboration.

Freeze these controls and [instructions](../../review/independence/prompts.md) before opening the reserved inputs. Proceed only as an offline measurement. No synthetic result is cleared for delivery. Preserving that boundary allows the study to include known failures and unreviewed controls.
