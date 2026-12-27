# Chernobyl and cancer | What can population records detect?

**Research in progress · Unreleased**

How large would a difference in cancer rates have to be for a study to detect it? This project starts with that question before attempting to interpret cancer incidence or mortality after the 1986 Chernobyl accident.

**The [first real-data audit](feasibility/README.md) checks coverage, not cancer risk.** Swedish aggregate records and hourly weather were retrieved. Exposure linkage remains unresolved. The power calculation below is synthetic. No attributable cases or deaths have been estimated. The protocol has not been formally preregistered or peer reviewed.

[Versioning](VERSIONING.md) · [Change history](CHANGELOG.md) · [Research protocol](PROTOCOL.md) · [Evidence and sources](EVIDENCE.md) · [Research log](RESEARCH_LOG.md) · [Contribution guide](CONTRIBUTING.md)

## What the calculation shows

Imagine two groups with equal person-time and **100,000 events combined**. If one group's rate were 1% higher, the specified test would detect the difference about **35%** of the time, conditional on that event total. About 65% of such tests would miss the difference. A missed difference would not establish equal rates.

| Hypothetical events across both groups | Smallest relative increase at 80% power | Power for a 1% increase |
|---:|---:|---:|
| 1,000 | 19.66% | 4.90% |
| 10,000 | 5.79% | 7.72% |
| 100,000 | 1.79% | 34.83% |
| 1,000,000 | 0.56% | 99.87% |
| 10,000,000 | 0.18% | >99.99% |

[Source C01](EVIDENCE.md) · [All 30 scenarios](power.csv) · [Calculation](power.py)

An event is one outcome, such as a diagnosis or a death, counted separately. The totals are neither population sizes nor historical counts. The calculation assumes independent Poisson counts and a two-sided test at a nominal 5% significance level. Discrete rejection thresholds explain why power can fall slightly below 5% for a small increase. Larger samples cannot correct screening differences, migration or exposure error.

## Reproduce the table

From the repository root in a fresh virtual environment, run the commands below. The reference run used Python 3.12.16 and SciPy 1.17.0.

```sh
python -m pip install -r requirements.txt
python -m unittest -v
python power.py
git diff --exit-code -- power.csv
```

The script overwrites the tracked CSV. The final command checks for changes against the Git index in a clean checkout. No random seed or external dataset is needed. See the [run record](RESEARCH_LOG.md) for the reference checksum.

## Scoping review in progress

[Expanded review](review/SR-20261227-02/README.md) · [Multilingual evidence](review/SR-20261227-02/EVIDENCE.md) · [Seven comparator designs](review/SR-20261227-02/METHODS.md) · [Original pilot](review/README.md)

The expanded search returned 5,568 database and citation occurrences. Identifier matching produced 3,409 candidate records and left 24 reference slots unresolved. Another 80 ranked web results are logged separately. These are retrieval counts. No final inclusion count is available.

## What happens next

Reconcile supplementary records, check multilingual sources independently and complete dual screening. Verify radiation measurements, residence history and surveillance before testing any association. A worldwide estimate cannot be inferred from this work.

All project documentation, code comments and change descriptions are written in English. To cite a result, link to the exact commit and claim ID. To report an error, include the relevant file, evidence and suggested correction. Keep personal health information out of public issues.
