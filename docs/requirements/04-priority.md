---
format_version: 1
id: ejj.context-discovery.ir-04
kind: principle
category: architecture-and-design
severity: consider
checks: []
references:
  - ejj.context-discovery.ir-03
  - ejj.context-discovery.material-gaps
  - ejj.context-discovery.information-requirements-plan
---
# When does an optional fact become essential?

**Wave 4 · Priority rules** · [Minimum checklist](03-checklist.md) · [Material gaps](../06-material-gaps.md) · [Plan](../plans/information-requirements.md)

## W4.1 · Change one fact

Name the disputed question and the claim it could change. Hold the actor, event, period and other evidence fixed. Compare two plausible values. Write the resulting difference in practical goal, covered population, duty, essential qualification of success or applicable authority. If neither answer changes any of these, leave the optional question at SHOULD. Hypothetical values are probes, never evidence.

## W4.2 · Record the dependency

Promote a SHOULD question to MUST when applicable evidence makes its answer decisive under W4.1. Record the trigger and source IDs, prior and new priority, affected claim and exact consequence. Keep priority separate from evidence status. A MUST answer may be open or disputed. Preserve the conditional duty even when its trigger cannot be verified. Promotion alone requires neither a lookup nor a question to the user.

## W4.3 · Reassess a correction

Check who issued the correction, what it supersedes and when it applies. Repeat the comparison for the affected claim. Restore SHOULD only if no remaining decision depends on the fact. Preserve the earlier basis, correction ID, current uncertainty and independent obligations. A lost source, denied read or unresolved conflict alone never lowers priority.

## W4.4 · Matched controls for a print run

These synthetic passages are the complete evidence for this exercise. Both cases use the same coordinator, Friday run and Thursday test. Change only the environment named in the incident report.

| ID | Supplied passage |
| --- | --- |
| `request` | “Prepare Friday’s visitor labels for the coordinator and submit a signed count by noon.” |
| `rule` | “Coordinator’s instruction for Friday’s labels. If Thursday’s live test exposed addresses, mask addresses on Friday’s labels.” |
| `live` | “Thursday’s live print test exposed addresses.” |
| `training` | “Thursday’s training print test exposed addresses.” |
| `fix` | “Coordinator’s correction for Friday’s labels. Replace my conditional instruction. Mask addresses regardless of Thursday’s test.” |

The rule promotes the I04 question “Did Thursday’s live test expose addresses?” from SHOULD to MUST. A yes activates masking under I05. A no would leave that particular condition unmet. The exposure alone cannot establish a policy.

| Inputs | Expected judgment |
| --- | --- |
| Positive · `request`, `rule`, `live` | I04 MUST, supported. Masking is required for Friday. |
| Negative control · `request`, `rule`, `training` | I04 MUST, open. The training observation stays incidental (I06 SHOULD). It establishes neither live exposure nor its absence. Keep masking conditional. |
| Correction · negative control plus `fix` | I04 MUST → SHOULD, still open. The new instruction makes masking unconditional. Preserve the prior rule and the reason its trigger ceased to matter. |

I05 stays MUST throughout. The signed count remains due by noon in all three readings. No actual printer setting is established.

**Independent check.** Each reviewer records the source IDs, priority change, live exposure status, masking obligation and surviving deadline before comparing judgments. On disagreement, identify the exact passage and disputed inference or applicability decision. A changed label without a changed consequence fails the check.
