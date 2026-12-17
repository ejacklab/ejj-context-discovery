# EJJ Context Discovery

An independent, two-file skill for finding the original evidence behind an everyday software development request in ChatGPT Work or Codex. It builds on [the v0.1 algorithm](docs/11-context-discovery-algorithm.md) and stops with the evidence and any material gaps.

**[Download v0.3](dist/ejj-context-discovery-v0.3.zip)** · [Execution instructions](.agents/skills/ejj-context-discovery/SKILL.md) · [Engineering concept](.agents/skills/ejj-context-discovery/references/concept.md) · [Release checks](review/v03/README.md)

## Install

- **Codex** can discover the skill in this checkout under `.agents/skills/`. For another repository, extract the ZIP into its `.agents/skills/` directory. For personal use, extract it into `~/.agents/skills/`. Choose one location. The resulting folder should be `ejj-context-discovery/` with `SKILL.md` directly inside. Start a fresh session and check the skills list.
- **ChatGPT Work** users with skill upload enabled can import the ZIP through the workspace’s skill manager. Enable the skill and select it by name in a fresh conversation. Upload availability and selection depend on the workspace. Live Work installation was not tested.

The archive contains only `SKILL.md` and `references/concept.md`. Keep them together. No runtime dependency, service, subagent, setup script or generated report is required.

## Try it

**Explicit in Codex**

> $ejj-context-discovery Find the original requirement and the current implementation of the upload exception. Two project reads maximum. No edits.

**Natural request for implicit selection where available**

> Gather the project context behind “keep the second option”. Find the original proposals and any later correction. Leave unresolved approvals open.

## When to use v0.3

Ask for discovery when an original decision, rule, implementation or assertion could change the work. Skip it when the request already supplies everything needed. The [concept](.agents/skills/ejj-context-discovery/references/concept.md) is optional.

- **Choose the proof.** Follow a test input through to the matching action and assertion. A test documents an expectation. Only a run record can show what actually ran.
- **Respect the remaining allowance.** If another step spent two of three lookups, discovery has one left. A failed lookup counts. Passing the same request back cannot renew the allowance.
- **Return useful partial evidence.** If approval is private but the guard is accessible, check the guard and preserve the approval gap. Include the status, original passages, locations and unresolved questions.

The skill works on its own. It does not install, invoke or require Intent Recovery, Evaluation or Impact Analysis. It grants no approval to act.

## Release history

| Version | Package | Evidence |
| --- | --- | --- |
| v0.3 | [Current ZIP](dist/ejj-context-discovery-v0.3.zip) | [Release checks and limitations](review/v03/README.md) |
| v0.2 | [ZIP](dist/ejj-context-discovery-v0.2.zip) | [Comparison with native Codex and v0.1](review/v02/README.md) |
| v0.1 | [ZIP](dist/ejj-context-discovery-v0.1.zip) | [Original trial](review/v01/README.md) |

## Design background

The [owner’s use case](docs/10-software-development-baseline.md) explains the five sources. The [project overview](docs/01-overview.md) and [three-skill design](docs/design/01-skill-architecture.md) describe the wider proposed workflow with Evaluation and [EJJ Intent Recovery](https://github.com/ejacklab/ejj-intent-recovery). This package performs discovery only. The historical studies below concern the wider design.

## Historical research and candidate specifications

- [Minimum information checklist](docs/requirements/03-checklist.md) is the primary reference for the [candidate information requirements](docs/requirements/README.md).
- [Schema and Evidence Integrity v0.2](docs/integrity/README.md) is an accepted candidate specification. Independent semantic review is mandatory before sending a clarification question or releasing a graph.
- [Evaluator independence](docs/plans/evaluator-independence.md) examines reviewer eligibility, prior exposure, inspection of original records and the effectiveness of independent review.

The [integrity verification report](docs/integrity/09-verification.md) explains which errors passed structural checks. The [replay instructions](docs/integrity/README.md#replay-the-checks) identify the pinned upstream checkout and local dependencies.
