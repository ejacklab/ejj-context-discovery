---
format_version: 1
id: ejj.context-discovery.ir-02
kind: principle
category: architecture-and-design
severity: consider
checks: []
references:
  - ejj.context-discovery.ir-01
  - ejj.context-discovery.information-requirements-plan
---
# Which facts can change the recovered intent?

**Wave 2 · Information inventory** · [Consumer requirements](01-consumer.md) · [Nine-wave plan](../plans/information-requirements.md)

## W2.1 · Questions and decisions

Use these questions to inspect available evidence. Ask the user only when a material decision remains theirs. Examples are synthetic.

| ID and family | What to check | Example and effect on the answer | Possible sources |
| --- | --- | --- | --- |
| I01 Original expression | Who said what? Was it requested, reported, quoted or hypothetical? | “The sign is dim” alone supports an observation and an intent gap. It does not request replacement. | T, U |
| I02 Subject and scope | Who acts and who benefits? Which object, event, place, period, repetitions and exclusions apply? | “Skip East Hall this Friday” leaves future Fridays unchanged. Two programs at the hall may both qualify. | T, U, F |
| I03 Practical outcome | What observable result counts as success for whom? Which thresholds and compatible ends apply? | Guests must read signs from ten metres and hear announcements. Keep both outcomes. | T, U, F |
| I04 Reason and history | What triggered the request? What failed or helped previously, and with what consequence? | Guests missed the exit after glare obscured a larger sign. Preserve the obstacle and visibility in glare as a success condition. | T, U, F, G |
| I05 Binding duties | Which methods, deadlines, independent deliverables, privacy rules, exceptions or cancellations bind this case? | A signed report remains due before opening even when no adjustment is needed. | T, U, F, G |
| I06 Present conditions | What holds now? What check succeeded, failed or remains unverified? | An afternoon test leaves evening visibility unverified. Keep the goal and qualify the need for adjustment. | T, U, F |
| I07 Relationships | What supports a contribution, part, dependency or incompatibility? Could the goal hold without the means or fail despite it? | Larger letters help reading. Persistent glare can defeat perfect enlargement. Mark sufficiency negative when established and necessity open absent evidence. | T, U, F, G |
| I08 Source support | Which exact passage and ID support each claim and link? Which speaker, authority, locator, version and effective date matter? | A rehearsal checklist cannot establish a live-show duty without evidence it applies. Keep its scope visible. | T, U, F, G |
| I09 Changes and disputes | Which earlier statement does an amendment withdraw or correct? Who can settle competing accounts and for which period? | A Friday waiver supersedes Friday’s duty only. Keep Saturday’s rule and any unresolved conflicting account. | T, U, F, G |
| I10 Uncertainty and access | What remains unknown, what could not be read and which plausible answers would change meaning? Must the user choose? | An unavailable assignment leaves program coverage open. Ask which programs if essential. A missing delivery receipt alone warrants no question. | T, U, F, G, L |

## W2.2 · Source checks in Codex

Use only permitted material relevant to this case. Each source code above identifies a possibility, never a grant of access.

- **T · Current conversation.** Locate the visible turn and speaker. Do not assume access to prior sessions.
- **U · Named upload.** Check that the actual passage can be read. A filename or preview cannot establish omitted terms.
- **F · Working file.** Check the applicable path, section and current contents, including relevant untracked files. Preserve a snapshot or digest if revision matters.
- **G · Git record.** Confirm the repository, revision and path are accessible. A shallow checkout can omit history. A newer commit alone does not establish effective policy.
- **L · Lookup result.** Record denied, unavailable, incomplete or unsuccessful checks separately. These establish limits on coverage only. If no permitted source answers a question, retain the unknown.

## W2.3 · Separate evidence, claims and inference

Consider a case with three supplied records.

| Source ID and exact text | Supported claim or challenge |
| --- | --- |
| `request` · “Prepare tonight’s signs.” | Explicit assignment. |
| `rule` · “Adjust only if unreadable. Submit a signed report before opening regardless.” | Explicit condition and independent duty. |
| `test` · “Tonight’s signs passed the readability check.” | Explicit test result. |

The finding “No adjustment is needed” has `basis: inference` and cites `rule` and `test`. The reason is that the applicable check passed and the rule makes adjustment conditional on failure. If `desk` also says “Tonight’s check failed,” preserve both observations with their IDs. Without evidence of precedence, leave the need for adjustment open. The report remains due either way.

## W2.4 · Reuse evidence within each case

Merge questions only when they ask the same thing about the same subject, period and applicable decision. Link the single `rule` passage to both I05 and I07. “Did the signs pass?” and “Was readability confirmed?” can share one I06 answer for that same test. “Is the report still due?” remains separate.

**Isolation check.** In case A above, remove the hypothetical dispute. In case B keep the identical request and rule but supply only a Thursday test for Friday’s show. Case A supports no adjustment. Case B leaves Friday’s readability unverified. Both retain the report. Resolve every source ID inside its own case even if the wording or ID matches another case.

**Exit check.** Each of the ten rows names an answerable question, a concrete consequence and a possible source. I06 describes the world while I10 determines what the unknown changes. I08 establishes support while I09 tests whether that support still applies.
