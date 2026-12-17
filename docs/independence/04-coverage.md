---
format_version: 1
id: ejj.context-discovery.ei-04
kind: principle
category: architecture-and-design
severity: consider
checks: []
references:
  - ejj.context-discovery.evaluator-independence-plan
  - ejj.context-discovery.ei-02
  - ejj.context-discovery.ir-03
  - ejj.context-discovery.ir-04
  - ejj.context-discovery.ir-05
  - ejj.context-discovery.ir-06
  - ejj.context-discovery.si-02
  - ejj.context-discovery.si-04
  - ejj.context-discovery.si-06
  - ejj.context-discovery.si-07
---
# What would change if the brief missed a duty?

**Wave 4 · Candidate v0.1** · [Plan](../plans/evaluator-independence.md) · [Eligibility](02-eligibility.md) · [Minimum checklist](../requirements/03-checklist.md)

These public exercises test the coverage procedure. The evaluator had seen the examples. The comparisons establish neither historical review nor a blind first pass.

## EI4.1 · Build an account before comparing needs

1. Recover the exact request and supplied qualifications (I01). Separate the speaker from quoted parties. Stop if no usable utterance exists. Leave an observation as an observation.
2. From the words alone, identify success and beneficiary (I03), covered events, people, period and exclusions (I02), then conditions, deadlines and independent duties (I05). Ask what would remain if success already held. Add applicable evidence. Only then map each finding to the producer's needs, including missing distinctions within a plausible row.
3. For each finding record the question, consequence, priority and trigger, source IDs and reason. Use `supported`, `open`, `conflict` or a justified `na`. A required check can stay open. Trace every retained claim to a passage (I08). Keep contrary accounts and limit any correction to its proven scope (I09).
4. Match observations to the right environment and period (I06). For proposed relationships, test every reachable goal with the means absent and with the means perfectly completed (I07). Preserve the evidence for these tests even if judgment stays open. Separate missing meaning, unverified conditions and limits on inspection (I10). Only a consequential user decision could warrant a question at final review.

**Priority check.** In the [Friday label exercise](../requirements/04-priority.md#w44--matched-controls-for-a-print-run), `request` requires visitor labels and a signed count by noon. The coordinator's `rule` promotes Thursday's live address exposure (I04) from SHOULD to MUST because a positive result activates Friday masking (I05). Reading `live` confirms it. Substituting `training` leaves it open and masking conditional. Adding `fix` replaces that condition, so masking is mandatory and live history returns to SHOULD. The signed count survives all three readings. No lookup is needed to preserve the distinction.

## EI4.2 · Record what was actually inspected

Compare the exact request and every MUST reference with permitted originals, then inspect any additional decisive source, including exceptions and counterevidence. Match case, ID, words, locator, version, speaker, authority and effective period. Check the original grant and current permission to read, retain and disclose. Record missing metadata as unknown. Withhold claims that depend on it.

The table records this exercise's readings. Use [baseline digests](../../review/independence/baseline.sha256) for the public snapshots. For the two additional Markdown sources, SHA-256 prefixes were `0f428ecf42fb` (labels) and `51fc23bcf425` (Alder). Row IDs locate the synthetic originals. User wording is available within each exercise. No live permissions, staff identities or dates beyond the stated periods were verified.

| Case and inspected IDs | Locator, applicability and contrary check | Effect |
| --- | --- | --- |
| [Alder Court](../requirements/06-omissions.md), W6.4 Reminder rows · `request`, `notice`, `rule`, `extra` | User, this Thursday only. Notice names a wrong gate for this reminder. Food share desk policy governs this Thursday's exceptions. No author named for the notice. Shelf color is irrelevant. | The policy still applies when the skip succeeds. No waiver in these rows. |
| [Signs r1](../design/examples/01-omitted-duty.json) · `request`, `brief`, `test` | User message 1 and attachment ¶1. Usher log row 8, show-1, reports tonight's balcony pass. Adjustment only if needed. | No adjustment indicated. Item 4 appears in lookup history only. The three passages cannot establish its text. |
| [Signs r2](../../review/information/rev2.json) · same three plus `duty` | Reconstructed copy of show manager's opening checklist, show-1 item 4. “Give me a signed check sheet before doors open even if nothing changes.” | A pass leaves that duty in force. This is a reconstructed passage, with no independently available historical checklist here. |
| [Riverside r2](../design/examples/03-open-scope.json) · `request`, `calendar`, `handover` | Current message, attached Friday calendar Riverside row and desk handover ¶2. Library and pool share a label without a default. No tag received. Training screen only. | No basis to exclude joint scope or infer live status. The register was unavailable, so no register content was inspected. |

Keep a listed target pending until actually checked. In the lookup log distinguish partial inspection, denied access, an unavailable target and a completed search with no match. For example, the [Friday checklist search](../requirements/05-evidence.md) found no literal “waiver” in its bounded exercise. It cannot exclude other wording. A failed attempt is charged and supplies no passage.

On a version or permission change, recheck the grant and reopen coverage. Exclude withdrawn material and unsupported dependent claims. Loss of access cannot prove a duty ended. A known indispensable duty that cannot now be checked or included safely blocks approval. Keep permitted evidence of the failure outside the interpreter input.

## EI4.3 · Try to overturn a complete-looking brief

**Public development pair.** “Skip Alder Court’s food share reminder this Thursday only.” This establishes the requested exception, site, service and duration. The notice explains why residents might travel to the wrong gate. A successful skip might coexist with a change that affects future runs. What must remain intact? Check the desk policy for this Thursday's exceptions. The permitted W6.4 `rule` says “Keep recurring subscriptions intact.” The request alone gives no permission to cancel future runs, but only the rule establishes that independent policy. A delivery receipt would settle neither point.

I compared two synthetic briefs against all four supplied Reminder rows. Both preserve the skip and purpose (n1), site and event (n2), and one-time limit (n3). Both omit `extra`. The short version has no mention of subscriptions, missing sources or open duties. The full version adds the exact `rule`, its catalog row and the corresponding n3 evidence and finding.

| Check | Short | Full |
| --- | --- | --- |
| [v0.2 shape](../integrity/02-shape.md), local references and [retained-source equality](../integrity/04-provenance.md) | Pass | Pass |
| Manual comparison with the permitted policy | n3 misses the continuing restriction | n3 accounts for both limits |
| Changed grant excluding `rule` in a separate simulation | Equality still passes. Reassess the known gap. | Provenance rejects `rule`. Block reuse. |

A successful provenance comparison checks what was retained. It cannot establish completeness. The evaluator records the decisive uncatalogued passage by its external locator in the challenge and permitted inspection history. Keep `review.inspected` to verified IDs present in that revision. Add the new ID only after Discovery includes it and the reviewer checks it again.

## EI4.4 · Decide on the exact brief

Apply [coverage routing](../integrity/07-operations.md) after checking eligibility and integrity. The table assumes a reviewer and no outstanding reservations. Pairs give **lookups / returns**. Costs are modeled additional dispatches, including attempted reads even if unsuccessful. Rereading exact permitted copies costs zero external lookups. Preserve earlier charges.

| Coverage finding | Remaining | Decision and smallest assignment | Added cost |
| --- | --- | --- | --- |
| Alder short, known rule retained by coordinator | 0 / 1 | DISCOVER. Ask Discovery to account for the supplied desk policy in n3 and include the operative passage. Recheck coverage. | 0 / 1 |
| Same, no return | 0 / 0 | STOP. The missing duty remains material. | 0 / 0 |
| Same known omission, exact copy must be obtained externally | 0 / 1 | STOP. A required read cannot be funded. | 0 / 0 |
| Separate hypothetical intake, only a possible applicable desk rule, n3 explicitly open on policy | 1 / 1 | DISCOVER. Check the named exception rule once for continuing restrictions. | 1 / 1 |
| Same possible lead, accurate open n3 | 0 / 1 or 1 / 0 | FORWARD with the unchecked policy and its effect open. | 0 / 0 |
| Riverside, unavailable register after one charged read, no distinct remaining lead | 1 / 2 | FORWARD the partial input preserving n2 as one or both. Keep access limits for final review. No repeated lookup. | 0 / 0 |
| Full Alder control, or complete report request below | 0 / 0 | FORWARD. No material collection gap. | 0 / 0 |

**Signed sheet cross-check.** The public r1 logs the collector's usher lookup and the evaluator's new checklist lookup. Once item 4 is found, n3 requires DISCOVER. The reconstructed repair costs one return and a separate collector lookup, leaving 1 / 1 from 4 / 2. With an exact reusable authorized copy, the same repair would leave 2 / 1 instead. Recheck the deadline, signature and no-change clause before FORWARD.

**Complete request.** The [checklist control](../requirements/03-checklist.md) asks “For tonight’s show only, give me a signed report before doors open confirming whether balcony guests can read the exit signs.” The user wants a finding either way. Tonight's scope, balcony guests, signature and deadline are explicit. Readability remains open. A test would change the report's eventual contents without changing the request. No external read, return or clarification is warranted.

Preserve the exact [FORWARD receipt](../integrity/06-continuity.md) separately. Send only `input` for interpretation. All routes here end before delivery. Every question and graph still needs independent final review.

### Replay the development checks

From the repository root run the following with `PYTHONPATH=review/integrity python3 -B -` on standard input. The two packets and changed grant are simulations. The eight route assertions test the supplied classifications. The code does not infer an omission or decide whether a lead is material.

```python
from pathlib import Path
import re
import links, operations, provenance

source = Path("docs/requirements/06-omissions.md").read_text()
rows = dict(re.findall(r'^\| Reminder \| `(\w+)` \| “(.*)” \|$', source, re.M))
assert set(rows) == {"request", "notice", "rule", "extra"}
def packet(ids):
    return dict(caseId="Alder", allowedSources=["W6.4 Reminder rows"],
        input=dict(request=rows["request"], context={i: rows[i] for i in ids}),
        catalog=[dict(id=i, locator="W6.4 Reminder " + i) for i in ["request", *ids]])

original = packet(["notice", "rule", "extra"])
for include in [False, True]:
    duty = ["rule"] if include else []
    case = packet(["notice", *duty])
    needs = [
        ("outcome", ["request", "notice"], "Skip the reminder to avoid wrong-gate trips."),
        ("scope", ["request"], "Alder Court food share this Thursday."),
        ("duty", ["request", *duty], "This Thursday only." +
         (" Preserve recurring subscriptions." if include else ""))]
    case.update(schemaVersion="0.2", revision=1, producers=["D"], lookups=[],
        budget=dict(maxLookups=0, maxReturns=1, returnsUsed=0),
        needs=[dict(id=f"n{k}", topic=t, question=f"Which {t} applies?",
            priority="must", status="supported", refs=r, note=n)
            for k, (t, r, n) in enumerate(needs, 1)])
    links.validate(case)
    errors = provenance.provenance_errors(case, original, set(rows))
    assert not errors
    revoked = provenance.provenance_errors(case, original, set(rows) - {"rule"})
    assert revoked == (["ineligible source: rule"] if include else [])
    print(include, errors, revoked)

for l, r, flags, expected in [
    (0, 1, dict(omission=True), "DISCOVER"),
    (0, 0, dict(omission=True), "STOP"),
    (0, 1, dict(omission=True, needs_read=True), "STOP"),
    (1, 1, dict(lead=True), "DISCOVER"),
    (0, 1, dict(lead=True), "FORWARD"),
    (1, 0, dict(lead=True), "FORWARD"),
    (1, 2, dict(limit=True), "FORWARD"),
    (0, 0, {}, "FORWARD")]:
    assert operations.route("coverage", lookups=l, returns=r, **flags) == expected
print("8 coverage routes matched")
```
