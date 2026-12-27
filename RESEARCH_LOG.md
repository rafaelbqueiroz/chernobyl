# Research log

Entries distinguish historical reconstruction from contemporaneous decisions. Add corrections as new entries. Dates refer to project decisions.

## 2026-12-27 · v0.1 · Retrospective entry

[Initial overview](https://github.com/rafaelbqueiroz/chernobyl/commit/f6df74ff216f75eb1e33dcc70736922410ee2dee) and [initial protocol and code](https://github.com/rafaelbqueiroz/chernobyl/commit/11cb0f7401c7f428c492a6fe8fe40b97b0946381).

- D01. Start with conditional power because aggregate event totals alone cannot identify attributable cases. Equal person-time and independence simplify the example and limit its applicability.
- D02. Keep a European feasibility pilot separate from worldwide coverage. No registry contrasts were analyzed. Published results and the synthetic calculations were already known when this entry was written.

## 2026-12-27 · v0.2 · Documentation revision

- D03. Adopt English for maintained documentation and future changes. Retain the Portuguese history for provenance. No changes to the statistical model, scenario grid or CSV.
- D04. Separate calculated results, external evidence and proposed work. Choose a scoping review to map available evidence before selecting any narrower synthesis. No claim of novelty or completed review.
- D05. Require a prospective record of decisions for any future confirmatory work. The initial calculation cannot be retrospectively preregistered. No registration identifier has been issued for this project.

### R01 · Local reproduction of C01

Python 3.12.16, SciPy 1.17.0. Commands are in the [README](README.md). Five unit tests passed. Regeneration produced 30 scenarios and the same CSV bytes. The reference SHA-256 of power.csv is shown below.

```text
32e3185a5eaed917b961fd48c7a6b00d7543afdb302590b04b07b8b3ca6f5357
```

The checks cover small-sample enumeration, null rejection bounds, symmetry, the 80% threshold and invalid inputs. Local reproduction does not establish external validity or independent replication.

## Next decision

Determine whether geographic boundaries, outcome definitions, screening information and person-time can be matched. Record exclusions before examining associations. If essential fields are missing, report coverage gaps.

## 2026-12-27 · D06 · Versioning

Use commit IDs for daily work and dated tags for reviewed research milestones. A single project-wide software counter would conflate editing, methodological changes and releases. Preserve both earlier draft labels.

## 2026-12-27 · D07 · Pilot SR-20261227-01

The [search plan](review/PLAN.md) was committed before this run. A capped PubMed-domain web search tested selection and charting. The [register](review/records.csv) retains each candidate. Four accessible reports were charted for contrasting designs. No independent reviewer verified eligibility. The added screening stage labels distinguish incomplete retrieval from pending assessment. No empirical registry contrast was examined.

D08. Prioritize pre-accident comparisons following R36 and distinguish food-pathway evidence from caesium deposition following R26. These are evidence-informed proposals for the next protocol revision, not hypotheses registered before reading these papers.

## 2026-12-27 · D09–D11 · Expanded retrieval

- D09. After the pilot, commit 467681afddb566dcdd4cf6ae2faeb944e1e4b6fc recorded the [expanded plan](review/SR-20261227-02/PLAN.md). The run adds unrestricted paging for the defined primary queries and targeted supplements. This was not a registered protocol.
- D10. After observing sparse Cyrillic retrieval, add PubMed language-index queries without outcome restrictions. Retain irrelevant hits until screening. The first citation pass missed a second page of 59 records. The final export includes it. Duplicate counts refer to identifiers only.
- D11. Add Seveso and European air pollution cohorts after planning to examine geographic grouping and incidence versus mortality. Keep external comparators separate. The [proposed validation exercise](review/SR-20261227-02/METHODS.md) follows reading the Swedish evidence and remains exploratory. No empirical risk model was fitted.

The archived CSV files passed checksum and reconciliation tests before publication. Full-text eligibility, independent screening and source funding disclosures remain open. No release tag was created.

## 2026-12-27 · D12–D13 · F01

- D12. Start [feasibility](feasibility/README.md) while literature review is pending. Sweden was selected after reading R36 and W19.1. Gävleborg tests access, not representativeness. Aggregate outcomes were visible during these checks. Disclose this prior access in any registration. No trend, dose or association model was fitted. The [later Swedish study](https://pubmed.ncbi.nlm.nih.gov/38912388/) was published in 2023. Its dose series ended in 2020.
- D13. Model-assisted votes may prioritize screening or flag disagreements. Different prompts or models alone do not establish independent review. Preserve the pending reviewer fields until separate, accountable eligibility decisions are recorded. The 100-per-spelling limits for Crossref and OpenAlex remain in the expanded search methods. ELAPSE and Fukushima inform design but do not resolve ascertainment bias here.

## 2026-12-27 · D14–D16 · SE01

- D14. Pause the 552 priority A records. Use only 1970–1985 diagnoses for the Sweden pilot. Prior visibility of F01 prevents a claim of full blinding. The [boundary audit](sweden/PLAN.md) preceded the global test. Heby was reassigned in denominators following administrative documentation and rate reconciliation. No later outcomes were examined to test discontinuities.
- D15. Lock internal standardization, sensitivity windows and shrinkage in commit 8007134db7af6824819f6be0287b8a79a68c97a3. [SE01 results](sweden/README.md) show baseline heterogeneity and limited rank stability. No prespecified exposure contrast, causal attribution or formal registration is claimed. Nonspatial smoothing avoids inventing adjacency for islands.
- D16. After baseline calculations, inspect SSM and SGU metadata separately. No linkage performed. Distinguish tiles and mixed survey vintages from numeric deposition estimates. Clarify ERA5 scope in F01. Archive public aggregate inputs for offline reproduction because a repeat SCB request returned HTTP 503.

R02. Following a transient SCB error, both source tables were retrieved again and the normalized CSV matched byte for byte. The offline analysis reproduced both published result tables. All 11 unit tests, both review integrity checks and the internal link audit passed.

## 2026-12-27 · D17–D19 · SE02

- D17. After seeing SE01 rankings, defer etiologic work and keep screening paused. Commit 6edecba14c9a8ce7bd03a3dd359ee93869a84849 recorded the historical validation plan before fitting. Only 1970–1985 outcomes entered the analysis.
- D18. Apply the locked rule to the [1978 placebo](sweden/se02/README.md). Select county-trend DiD despite wider intervals because the more precise methods exceeded the drift limit. Record the conditional design in section 8 of the protocol. No later outcome access authorized by this decision.
- D19. Keep the [environmental extraction](sweden/se02/environment/README.md) separate. Verify two levels of precision, preserve the Heby discrepancy, and defer geographic linkage. No individual dose estimates.

R03. The historical output files and adjacency reproduced byte for byte. A regression test caught rounding of 19/21 coverage in the CSV. The rule now compares recovered integer counts and selection is unchanged. All 17 unit tests, both review checks and internal links passed. The environmental extractor reproduced both hashes. No release or independent review.

## 2026-12-27 · D20–D22 · SE03

- D20. The design in 5af3b53d639f9993601ce2cefeba5e3569b71926 followed SE02, deposition review and initial SCB checks. It preceded SE03 simulations. Use the named high and lower groups on historical outcomes for the first grouped placebo. D19's separation is retained for later diagnoses. No new post-1985 diagnosis data were accessed. Prior F01 visibility still precludes a claim of complete blinding.
- D21. Reconstruct a separate [population-weighted series](sweden/se03/GEOGRAPHY.md) from 1985 stocks. Transfer Heby to 03, bound later splits and preserve source files. Retain the locked exclusion of 03 and 19. An exploratory 2007 population availability check supplied no analytic weights.
- D22. [SE03](sweden/se03/README.md) failed both error and power requirements. Keep the main model and the negative results. Defer new endpoints. Withhold protocol freeze and SE04. Monte Carlo intervals were added after initial output inspection to quantify numerical uncertainty. Original power, bias and placebo files reproduced byte for byte.

R04. All 23 unit tests, both review integrity checks and the Markdown link check passed. A repeated run matched all five SE03 CSV hashes. No release or external review.
