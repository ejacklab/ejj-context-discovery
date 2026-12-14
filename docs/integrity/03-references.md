---
format_version: 1
id: ejj.context-discovery.si-03
kind: principle
category: architecture-and-design
severity: consider
checks: []
references: []
---
# Resolve references within one snapshot

## SI3.1 · Identity

The coordinator binds an inquiry to its original case ID. A positive revision selects one candidate within that inquiry. Source, need, graph node and actor IDs occupy separate namespaces. Equal spelling across namespaces does not create a link. Reserve `request` for the original utterance. Source IDs must be unique across both named maps. A lookup attempt is identified within a case by its one-based position in the cumulative log. Preserve that prefix across revisions. The actor identifies a participant, never an attempt.

The [checker](../../review/integrity/links.py) resolves unqualified names locally. A boundary check must compare any incoming case ID against the retained inquiry before reusing a reference. An isolated snapshot cannot reveal a wholesale rename, a forged actor or a copied passage under an existing name.

## SI3.2 · Reference targets

Each source has exactly one catalog row. Corrections target other sources without cycles. A need cites sources, a lookup names a need, and a review inspects sources and affects needs. Open or inapplicable needs may have empty references when no passage is available. Explain the gap in the note. Empty evidence cannot support a settled claim. Review revision, producer separation and budget counts are checked within the candidate. History and actual permissions require separate checks.

## SI3.3 · Graph checks

Local checks resolve each node, edge and check's source IDs and flag missing inference notes. The [pinned helper](https://github.com/ejacklab/ejj-intent-recovery/blob/ae81143adcc08cc6c4d2c0593c2fe85ae66f7463/src/skills/ejj-intent-recovery/graph.mjs) receives only input and graph. It checks node IDs, endpoints, roles, evidence structure and one necessity and sufficiency check per distinct contributor and reachable goal. Direct and indirect paths can share a pair. A correction cycle is invalid even when a shared objective is legitimate. Reviewers still check whether original passages actually support the claims, relationships and judgments.

## SI3.4 · Verification

Run `python3 -B -m unittest discover -s review/integrity` from the repository root with Node and a clean upstream checkout at the pinned revision configured via `EJJ_INTENT_ROOT`. The [seven reference tests](../../review/integrity/test_links.py) exercised four valid examples and all six frozen consistency mutations. They also rejected duplicate and dangling names, crossed namespaces, correction loops, unsupported references, missing inference notes and missing direct or indirect checks. A direct and indirect route to the same goal passed with one check for that pair. After removing the direct edge, omitting that check still failed.

Two cases with identical input and distinct case IDs passed separately. Reusing the second under the first case's retained boundary failed the provenance check. This distinction requires an independent original. The first test run expected missing notes to be named in the diagnostic. Shape validation already rejected all three at the parent field with the required-property rule. The assertion now accepts that earlier rejection. All seven tests passed on rerun.
