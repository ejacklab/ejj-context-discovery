---
format_version: 1
id: ejj.context-discovery.si-05
kind: principle
category: architecture-and-design
severity: consider
checks: []
references:
  - ejj.context-discovery.si-03
  - ejj.context-discovery.si-04
---
# What survives an evidence change?

## SI5.1 · Establish the revision boundary

Within one inquiry, preserve the original request. Append a clarification, correction or superseding instruction under its own ID. For an edited original compare the full passage, group and catalog entry even when the ID is unchanged. Recheck the [source boundary](04-provenance.md) on every handoff. Additions, edits, withdrawals, changes in source order, access or applicable authority require a higher revision and fresh coverage review. Discard the old verdict and rebuild the graph before release. An unchanged comparison grants no approval.

A new task or replacement request starts a separate case with no inherited approval. The coordinator must detect a new assignment even if the words match. Use the effective period stated by the applicable authority. An upload date, commit timestamp or later position alone cannot settle precedence.

## SI5.2 · Trace the effect beyond old references

The [comparison prototype](../../review/integrity/revisions.py) takes permitted snapshots after [reference checks](03-references.md). Supply `access_changed=True` when grants change independently of source labels. Direct hits identify prior need and node IDs and zero-based edge and check positions. They are starting points only. The caller must enforce the returned invalidations. This diagnostic neither edits snapshots nor compares verdicts.

Reassess each need and its priority against the complete revised brief. A new statement may contradict a claim with no changed references. Trace affected nodes through incoming and outgoing links, retest each reachable contributor–goal pair and reconsider the question. Preserve independently supported duties after checking their own sources. For example, losing `test` reopens `ready` and the preparation check. The purpose of the `prepare` → `read` edge remains supported by `request` and `brief`. The signature still follows from `duty`. Missing visibility alone requires no question.

## SI5.3 · Separate withdrawal from cancellation

Supersede only the clause explicitly replaced by an applicable authority for the same subject and period. Retain both permitted passages and identify the affected scope. Preserve competing readings when precedence is unresolved. Neither a missing passage nor revoked access cancels a duty.

Remove withdrawn text from the next input, catalog and derived claims. Rebuild from remaining permitted originals. If a single source disappears, keep a claim only where rechecked independent evidence supports it. Otherwise report the affected issue as open without repeating restricted content. If the request itself cannot be retained, stop interpretation.

After revocation do not reopen the former snapshot for comparison. Invalidate coverage and the graph unconditionally. Retain only expressly permitted audit metadata, such as a non-sensitive event ID and disposition, or nothing if disallowed. Remove restricted copies and derivatives from managed records. If removal cannot be verified, disclose that limit and withhold assurance. The prototype neither manages storage nor detects permission changes itself.

## SI5.4 · Compare the changed conclusion with a control

Manual readings of independent variants of the [signed-sheet case](../design/examples/02-reviewed-result.json). Assume the show is at East Hall and the original checklist applies. Each row starts from the same confirmed visibility and signed sheet due before doors open.

| Trigger | Changed or contested conclusion | Unaffected control |
| --- | --- | --- |
| Manager replaces `duty` under the same ID with “No signed sheet is due.” | Reject the old `sheet` claim. The replacement waives the duty. | The usher’s check still indicates no adjustment. |
| Manager adds “West Hall only. No signed sheet is due.” | Recheck applicability. The waiver changes nothing at East Hall. | The East Hall signature and deadline survive. |
| Manager corrects only “before” to “after” in `duty` | Change the deadline to after doors open. | The signature and “even if nothing changes” still apply. |
| Add an equally applicable notice saying no sheet is due, without precedence | Retain both accounts. Mark the duty disputed even though no original reference changed. | Visibility remains confirmed. |
| Withdraw `duty`, its only support | Leave the duty open. Neither a signature nor a waiver is established. | Keep confirmed readability. |
| Withdraw `duty` with a separate permitted signed instruction still in force requiring the same sheet before doors open | Recheck and cite the independent instruction alone. | Signature and deadline survive. |

The [tests](../../review/integrity/test_revisions.py) check change detection on synthetic source projections. Run `python3 -m unittest discover -s review/integrity -p test_revisions.py` from the repository root. These probes isolate the comparison step. They cannot establish semantic agreement, authorize source access or certify a rebuilt snapshot.
