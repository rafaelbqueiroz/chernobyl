"""Reconcile pilot screening records. Run with Python 3.12."""
import csv
from collections import Counter
from pathlib import Path


def read(name):
    with Path(__file__).with_name(name).open(encoding="utf-8") as source:
        return list(csv.DictReader(source))


hits = read("hits.csv")
records = read("records.csv")
lookup = {r["pmid"]: r["record"] for r in records}
assert len(lookup) == len(records) == len(set(lookup.values())) == 36
assert [(h["query"], h["rank"]) for h in hits] == [
    (f"Q{i:02}", str(rank)) for i in range(1, 11) for rank in range(1, 5)
]
seen = set()
for h in hits:
    assert h["record"] == lookup[h["pmid"]]
    assert h["match"] == ("repeat" if h["pmid"] in seen else "first")
    seen.add(h["pmid"])
assert seen == set(lookup)
counts = Counter(r["stage"] for r in records)
assert counts == dict(report_sections_charted=4, exclude_feature=1,
                      full_text_access_pending=1, full_text_lookup_pending=1,
                      awaiting_report_review=29)
print(len(hits), "hits,", len(seen), "unique records,", counts)
