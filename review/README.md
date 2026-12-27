# Chernobyl and cancer | Scoping review pilot

**SR-20261227-01 · 27 December 2026 · Unreleased · Single-pass screening**

## Summary

This pilot maps how published research connects environmental measurements, estimated organ doses and cancer outcomes. Ten capped web searches targeting PubMed returned 40 records, 36 unique. Four reports were examined beyond their abstracts. The sample illustrates why exposure assignment, pre-existing geographic differences and detection practices matter. It does not estimate a global burden or establish a research gap across the entire literature.

[Plan](PLAN.md) · [Search hits](hits.csv) · [Screening register](records.csv) · [Evidence chart](CHART.md) · [Reporting checklist](CHECKLIST.md) · [Count verification](verify.py)

## Selection and limitations

The [plan commit](https://github.com/rafaelbqueiroz/chernobyl/commit/35033ad4b1868ecea5f1aeb3d86987864a7a8f7b) preceded retrieval. Earlier reading informed the questions. The web search service used a PubMed domain filter, four results and a 4,000-token budget per query. Rank is the returned order. Search rankings can change. The CSV files preserve the returned identifiers rather than copyrighted abstracts.

| Selection step | Records |
|---|---:|
| Returned across Q01–Q10 | 40 |
| Repeated PMIDs removed | 4 |
| Unique titles and available abstracts or excerpts screened | 36 |
| Provisional exclusion at screening, anniversary feature R32 | 1 |
| Candidates for report assessment | 35 |
| Full-report lookups prioritized | 6 |
| Report sections charted | 4 |
| Retrieval unresolved, R02 and R34 | 2 |
| Remaining candidates awaiting report assessment | 29 |
| Final inclusions after independent review | Pending |

Run `python review/verify.py` from the repository root to reconcile counts. This flow describes the pilot only. PubMed records are publications, not independent populations. The Estonian follow-ups and the Ukrainian screening papers require cohort linkage before any synthesis.

The single AI-assisted pass used titles and available excerpts, some truncated. Retrieval used exact titles and PubMed Central lookups for R02, R05, R09, R18, R34 and R36. R02 encountered an access challenge and R34 yielded a bibliographic record. Related papers returned during lookup were not silently substituted. R17 and R32 received additional title checks. The screening register is provisional. No independent second reviewer, adjudication, author contact, formal bias appraisal or pooled estimate was available. Only English search terms were used. Q10 returned no dedicated North American or Japanese incidence study. This says little about what exists outside Europe.

## What the pilot changes

1. **Start with a pre-1986 comparison.** R36 found geographic differences before exposure. Test whether exposure categories predict earlier rates using comparable age groups and unchanged boundaries. Report differences even if they weaken the hypothesis. A null comparison alone cannot validate causal identification.
2. **Match the exposure measure to the outcome.** R26 distinguishes caesium deposition from iodine in grass and milk. Audit what each source measures before linking records. A precipitation map alone cannot identify thyroid dose.
3. **Separate screening rounds and mobility.** R02 concerns incident diagnoses on repeat screens. R09 illustrates why residence at diagnosis can misclassify historical exposure. Record examination intensity, participation, migration and residence dates before selecting a model.
4. **Keep mortality separate.** R18 distinguishes cancer diagnoses, cause-specific deaths and all-cause deaths. Compare coding and coverage separately. A projected excess cannot be validated against an observed total.
5. **Test detectability under realistic conditions.** Use empirically justified denominators, regional correlation, unequal surveillance and exposure error. Report false positives as well as power. The existing synthetic calculation is only a baseline.

## Proposed contribution and decision point

Build a public registry-by-period eligibility table before fitting any associations. For each candidate record document boundary changes, pre-1986 rates, migration coverage, screening intensity, population denominators, exposure units, source rights and uncertainty. Classify comparisons as feasible, descriptive only or unsupported with explicit reasons. The pilot supports the usefulness of this exercise. Its originality remains untested.

Next, run uncapped searches directly in bibliographic databases, include Russian and Ukrainian terminology with language review, search UNSCEAR, IARC and national reports, follow citations and verify overlapping populations. Log each search separately. Use two independent reviewers for screening, reconcile disagreements and publish full-text exclusions before issuing a review snapshot.
