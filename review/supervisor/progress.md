---
format_version: 1
id: ejj.context-discovery.review-progress
kind: principle
category: architecture-and-design
severity: consider
checks: []
references:
  - ejj.context-discovery.review-findings
  - ejj.context-discovery.review-decisions
---
# Six-agent design review · 14 December 2026

**36 of 36 checkpoint reports received. All six reviewers finished.** The supervisor consolidated the messages below as the review progressed. This measures completion of review work. It does not score the design.

[Findings and evidence](findings.md) · [Recommended decisions](decisions.md) · [Reviewed file hashes](design.sha256)

## A1 · Scope and first principles · intent

1. **Understand.** Establish whether Codex can collect evidence for supplied-brief interpretation without permission to execute the underlying request.
2. **Investigate.** Architecture lines 28–32 and 66–72 separate direct, reviewed and provisional paths. Information model line 73 addresses chronology.
3. **Challenge.** A reviewer can inherit earlier judgments. The supervisor directed A2 to pursue this and asked A1 to test whether discovery requires prior knowledge of a hidden goal.
4. **Evaluate.** Separate participants can share the same prior assumptions. Benefits of two checks remain unmeasured.
5. **Recommend.** Preserve a provisional path and make prior exposure explicit.
6. **Verify.** A bridge request supplies a subject before any motive is known. Follow linked accounts of prior failures. Without the chief's account, medical access stays unproven.

## A2 · Architecture and access · access

1. **Understand.** Check who owns collection, independent review and interpretation.
2. **Investigate.** Native Codex can start a reviewer without inherited history and can exchange staged messages.
3. **Challenge.** A default full-history assignment or an early candidate message defeats an unprompted first assessment.
4. **Evaluate.** A separate assignment shares the workspace. It provides no access isolation or guarantee of independent conclusions. Apply the quoted-data rule to Evaluation too.
5. **Recommend.** Collect the reviewer's initial omission hypothesis before providing the candidate. Keep a single coordinator.
6. **Verify.** Architecture line 72 requests this order. Flow lines 42–45 omit the return message. Schema lines 139–145 contain no evidence of timing.

## A3 · Information integrity · graph

1. **Understand.** Separate shape, link integrity, helper checks and semantic review.
2. **Investigate.** The exit-sign examples show revisions 1 and 3. Revision 2 is narrative only.
3. **Challenge.** Seven changes to the final snapshot passed the schema and upstream graph helper. The supervisor reran these with the cross-record checks and added three controls.
4. **Evaluate.** A final verdict cannot by itself show which evidence the earlier reviewer checked.
5. **Recommend.** Compare against the prior coverage decision and cumulative operations before accepting a final result.
6. **Verify.** All original examples passed their applicable checks. The lookup prefix and consumed return were consistent across the two exit-sign snapshots.

## A4 · Discovery and process · lexical

1. **Understand.** Trace the six waves, handoffs and limits.
2. **Investigate.** FORWARD appears before terminal outcomes in the prose. The schema forbids FORWARD with a graph.
3. **Challenge.** Set remaining returns to zero while a useful lookup remains. The text lacks a clear route for a possible omission.
4. **Evaluate.** If a dispatch is interrupted, an automatic retry may double-spend the last allowance.
5. **Recommend.** Record coordinator failures, rejected drafts, reservations and consumed returns even when a valid snapshot cannot be formed.
6. **Verify.** Existing examples cover DISCOVER, RELEASE and ASK. They do not demonstrate interruption, simultaneous defects or an exhaustion boundary.

## A5 · Evaluation and failures · adaptive

1. **Understand.** Check evidence sufficiency, missing sources and disagreements.
2. **Investigate.** A missing source routes to Discovery. A duty lost despite available evidence routes to Recovery.
3. **Challenge.** Contradictory records differ from a reviewer and producer disagreeing over the same passage.
4. **Evaluate.** The unavailable register leaves a user-owned choice in Riverside. An uncheckable decisive assertion needs a different response.
5. **Recommend.** Cite the passage and criterion, correct specific defects within budget and withhold certification if the review itself remains compromised.
6. **Verify.** The three walkthrough outcomes are defensible. Conflict and indispensable-source cases still need dedicated examples.

## A6 · Verification and cost · semantic

1. **Understand.** Inspect baseline performance, comparison methods and simpler alternatives.
2. **Investigate.** The supplied-brief evaluation and lexical probe are bounded. Neither measured independent reviewer benefit.
3. **Challenge.** A cap on new reads does not bound total words, repeated interpretation or elapsed time.
4. **Evaluate.** Use all authorized records on small cases as a control. Separate operational reviewers from blinded scoring judges.
5. **Recommend.** Vary review timing on matched cases with the same evidence access, interpreter and rubric.
6. **Verify.** Reran the lexical probe and replayed upstream progress records. Attempt accounting and evidence quality need separate checks.

## Supervision record

The six participants were returning Codex agents, each assigned a distinct review area. They could have seen earlier project context. This review did not simulate a blind first encounter. The supervisor redirected A1 after overlap with A2 and independently checked A3's structural results. No reviewer edited the candidate.

The [666 progress record](verification.jsonl) covers the supervisor's repeat verification commands. The plan's commit identifies the base checkout. The draft files were untracked, so the SHA-256 manifest identifies the actual review target. The messages above are stage summaries. The verification log does not claim to reconstruct agent start times or measure their duration.
