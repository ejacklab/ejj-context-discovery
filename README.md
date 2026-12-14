# EJJ Context Discovery

How can Codex find the evidence needed to recover a user's intent and check that no essential duty, qualification or valid choice was lost?

Start with the [project overview](docs/01-overview.md) and [three-skill design](docs/design/01-skill-architecture.md). The design connects Discovery, Evaluation and [EJJ Intent Recovery](https://github.com/ejacklab/ejj-intent-recovery). This repository contains specifications, synthetic examples and research checks. It does not deploy a retrieval service.

## Current specifications

- [Minimum information checklist](docs/requirements/03-checklist.md) is the primary reference for the [candidate information requirements](docs/requirements/README.md).
- [Schema and Evidence Integrity v0.2](docs/integrity/README.md) is an accepted candidate specification. Independent semantic review is mandatory before sending a clarification question or releasing a graph.
- [Evaluator independence](docs/plans/evaluator-independence.md) examines reviewer eligibility, prior exposure, inspection of original records and the effectiveness of independent review.

The [integrity verification report](docs/integrity/09-verification.md) explains which errors passed structural checks. The [replay instructions](docs/integrity/README.md#replay-the-checks) identify the pinned upstream checkout and local dependencies.
