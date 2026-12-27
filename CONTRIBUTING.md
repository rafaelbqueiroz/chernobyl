# Documenting research changes

Write documentation, comments, figure labels, issue descriptions and commit messages in English. Preserve original source titles and identifiers when needed for accurate citation.

## Before proposing a result

1. Assign a stable claim ID in [EVIDENCE.md](EVIDENCE.md). Label the claim as external evidence, calculated result, interpretation or hypothesis. Specify population, time window, unit, uncertainty, source location and limits. Keep planned analyses separate from completed work.
2. For each dataset record provider, URL or DOI, version, retrieval date, terms, file checksum, geography, time span, units, missing values, transformations and exclusions. Do not publish personal data or restricted files.
3. Record decisions in [RESEARCH_LOG.md](RESEARCH_LOG.md) with date, ID, rationale, alternatives, evidence already seen, affected outputs and whether the change departs from a registered plan. Preserve earlier entries.
4. For a run, include code revision, inputs, environment, commands, seeds when applicable, checks, failures and output hashes. Recompute all summary tables. Explain differences before replacing a result.
5. For an error, link the affected claim and revision, explain the consequence and add a dated correction. Mark superseded findings wherever they appear.

## Review questions

- Could another reader reproduce each number and identify its denominator?
- Are model projections, observations and hypothetical scenarios clearly separated?
- Are uncertainty, alternative explanations and missing data visible beside the claim?
- Does the wording stay within the study design? Avoid individual causal claims from regional associations.
- Are null, conflicting and inconclusive results retained?

Follow the [versioning policy](VERSIONING.md). Keep daily work under Unreleased.
