# Chernobyl and cancer | Expanded scoping review in progress

**SR-20261227-02 · 27 December 2026 · Unreleased**  
[Search plan](PLAN.md) · [Selected findings](EVIDENCE.md) · [Seven comparator designs](METHODS.md) · [PRISMA-ScR audit](CHECKLIST.md) · [Candidate index](candidates.csv) · [Screening queue](queue.csv)

## What to take from this search

How can historical records distinguish an exposure gradient from pre-existing geographic differences, changes in detection and mobility? The expanded search identifies candidate literature and contrasts designs. It has not established a pooled effect or completed full-text screening.

The Swedish studies illustrate the difficulty. Geographic baseline differences predate the accident, while later dose estimates are sensitive to lifestyle adjustment. Russian worker reports illustrate how a comparison with the national population can differ from a dose comparison within workers. Ukrainian sources distinguish screening rounds, thyroid nodules, confirmed cancer and changes in the population at risk. See the [evidence chart](EVIDENCE.md) for source-specific qualifications.

The most useful next analysis is a comparison of how estimates change under plausible definitions of exposure, detection and baseline incidence. [Seven outside examples](METHODS.md) supply design options, including the Seveso chemical accident and European air pollution cohorts. They supply no Chernobyl risk coefficients.

## Retrieval accounting

| Direct search route | Exported occurrences | Coverage |
|---|---:|---|
| PubMed ESearch PM1–3 | 1,595 | All returned IDs for the defined queries |
| Europe PMC EP1–3 | 1,598 | All returned hits, paged |
| Crossref CR1–2 | 200 | First 100 ranked results per spelling |
| OpenAlex OA1–2 | 200 | First 100 ranked results per spelling |
| PubMed Russian language supplement | 1,206 | Broad accident query without an outcome filter |
| PubMed Ukrainian language supplement | 444 | Same design, including bilingual records |
| Europe PMC forward citations | 231 | Three seed articles, all returned pages |
| Europe PMC references | 94 | Same seeds, including unresolved references |
| **Total occurrences** | **5,568** | Before matching |

| Reconciliation step | Count |
|---|---:|
| Citation slots lacking a usable identifier, kept [separately](unresolved.csv) | 24 |
| Repeated occurrences matched by identifier | 2,135 |
| Candidate keys | 3,409 |
| Of which linked to a pilot PMID | 35 |
| Candidate keys without a pilot match | 3,374 |
| Final eligible reports and independent studies | Pending |

These counts refer to records, not cases. The broader language searches include unrelated clinical and laboratory papers. They do not establish that 1,650 papers address cancer. The pilot's PMID 16118030 was not recovered and remains in the original register. The other 35 pilot matches are already part of this index. Do not add the two runs together.

**Separate supplementary route.** [Web log](web.csv) contains 80 ranked results from 20 single-query searches, four per query, 4,500-token response budget. There were 76 distinct URLs after removing fragments. W01–04 cover UNSCEAR, IARC, WHO and IAEA through site search. W05–08 and W15–16 target regional and native-language evidence. W09–13 and W17–18 sample comparators. W14 and W19–20 target specific Chernobyl questions. A returned label may be incorrect or truncated. Pages and editions may duplicate publications in the index. They remain outside the database flow pending reconciliation. Additional lookups of known IDs are verification, not new records.

## Decisions and limitations

The [plan commit](https://github.com/rafaelbqueiroz/chernobyl/commit/467681afddb566dcdd4cf6ae2faeb944e1e4b6fc) followed the pilot and endpoint probes. Cyrillic queries alone returned zero PubMed records and one Europe PMC hit. Broad language-index searches were added to reduce dependence on translated titles. A Russian or Ukrainian language tag is not evidence that a complete original-language text was examined. Source passages and abstracts were read selectively without independent translation verification.

The first OpenAlex availability probe encountered a rate limit. Both formal queries succeeded. Crossref and OpenAlex use broad relevance ranking, not Boolean equivalents of the primary searches. Their provider totals include unrelated results. The two non-radiation comparator searches were added after planning. Search dates are not publication eligibility filters. Verify publication dates, study dates and language at screening. No formal preregistration, independent duplicate screening or completed evidence grading is claimed.

All 3,409 keys are pending formal dual screening. [Queue](queue.csv) order uses title patterns only. A combines exposure and outcome terms (552), B flags other outcome or exposure-method combinations (628), C retains everything else (2,224), and M marks missing titles (5). The heuristic is unvalidated and may miss translated terminology. It excludes nothing. Check M and sample every group in calibration. Use separate blinded copies for each reviewer before reconciliation. Check references without identifiers, web matches, related cohorts, inaccessible full texts and full-text exclusion reasons before a review release.

## Reproduction

The frozen inputs are [results](results.csv), [supplement](extra.csv), [PubMed metadata](pubmed.csv), the [pilot register](../records.csv) and the two query logs ([main](queries.csv), [supplement](extra_queries.csv)). The supplementary queries report all pages after a second retrieval pass. Publication titles and native search terms are preserved as bibliographic data. Abstracts and full articles are not distributed.

Run from this directory using Python 3.12 and the standard library. The first command verifies the existing snapshot. The remaining commands rebuild the index and queue in a disposable copy. Do not overwrite completed reviewer decisions.

```sh
python verify.py
python reconcile.py
python queue_review.py
python verify.py
```

For a new search, copy the scripts into a new run directory beside this one, retain the relative path to the pilot and set REVIEW_CACHE to a new private directory. Run retrieve.py, expand.py, enrich.py and unresolved.py in that order, then reconcile.py and queue_review.py. Inspect provider errors and update the audit for the new run. Live rankings and metadata can change. The web log is a saved export and cannot be regenerated by these scripts.

Match by PMID, then normalized DOI with a unique PMID crosswalk, otherwise source and accession. No fuzzy title merging. The hits column stores query and one-based rank. PubMed metadata were recovered for 3,197 of 3,200 MED identifiers. The missing IDs 33232028, 31869154 and 25590109 remain candidates. A DOI match is a bibliographic link, not evidence of independent participants.
