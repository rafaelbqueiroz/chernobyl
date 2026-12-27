# Versioning and citation policy

Adopted 2026-12-27. The repository is a working research record. Its default state is **Unreleased**. A commit records work. A release identifies a reviewed snapshot intended for reuse.

| Object | Identifier | When it changes |
|---|---|---|
| Work in progress | Full Git commit SHA and path | Every saved change |
| Research decisions and claims | Stable IDs such as D06 and C01 | Append a dated change or correction without reusing IDs |
| Search run | Date and sequence, e.g. SR-20261227-01 | New retrieval, even with the same query |
| Frozen protocol | protocol-YYYY-MM-DD.N | A reviewed baseline or a substantive amendment |
| Evidence snapshot | review-YYYY-MM-DD.N | Reviewed export with screening records and search cutoff |
| Software | Separate software-vMAJOR.MINOR.PATCH tag | Only after a public interface and compatibility policy exist |

The last three rows describe future annotated Git tags. N starts at 1 per artifact and date. These examples do not imply existing tags. Never move a published tag. A change to a question, endpoint, eligibility rule or model needs a dated rationale and disclosure of results already seen. A typo needs a commit only. A release correction gets a new tag, links to the affected snapshot and preserves the original.

## Why use different identifiers?

A research amendment can matter even when code is unchanged. [Semantic Versioning](https://semver.org/) describes software compatibility with a public API. The project currently has no declared stable API. Calendar dates distinguish research snapshots without suggesting a percentage of completion. Data provenance also requires the provider version, retrieval date and checksum.

## Publication checklist

1. Review the diff, log substantive decisions and verify links, counts, tests and source permissions.
2. Record the scope, cutoff, unresolved limitations, reviewer, checksums and exact parent or source revision in the change history. For a review, reconcile independent screening and include the reporting checklist.
3. Tag the approved commit and publish release notes. Archive a persistent copy when possible. A Git tag alone is not preregistration.
4. Cite a draft using repository URL, full SHA, path and claim or run ID. Cite a release using its tag, resolved SHA and archival identifier if available.

The historical labels 0.1 and 0.2 refer to early drafts. Preserve them in the log. No renumbering, retroactive tags or history rewriting.
