"""Extract only Cs-137 fields from the archived edition of Tables 7 and 8."""

import csv
import hashlib
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

SHA = "57697e6460833b2f84c98a7306fe700c20638f93f3fdc8b81fca5ebad1898a07"


def read_tables(pdf):
    if hashlib.sha256(pdf.read_bytes()).hexdigest() != SHA:
        raise ValueError("Source edition changed")
    text = subprocess.check_output(
        ["pdftotext", "-layout", "-f", "15", "-l", "22", str(pdf), "-"]
    ).decode()
    text = unicodedata.normalize("NFC", text)
    counties, towns = [], []
    for line in text.splitlines():
        row = re.fullmatch(
            r"\s*(\d{1,4})\s+(.+?)\s+(?:(\d{1,2})\s+)?(\d+\.\d{3})\s+"
            r"[\d.]+\s+[\d.]+(?:\s+[\d.]+)?\s*",
            line,
        )
        if row:
            code, name, parent, value = row.groups()
            if parent:
                towns.append((code.zfill(4), name, parent.zfill(2), value))
            else:
                counties.append((code.zfill(2), name, value))
    return counties, towns


def save(pdf, out):
    counties, towns = read_tables(pdf)
    codes = {c[0] for c in counties}
    print(
        len(counties),
        len(towns),
        "prefix discrepancies",
        [t for t in towns if t[0][:2] != t[2]],
    )
    if len(counties) != 21 or len(codes) != 21 or {t[2] for t in towns} != codes:
        raise ValueError("County coverage changed")
    if len(towns) != 290 or len({t[0] for t in towns}) != 290:
        raise ValueError("Municipal coverage changed")
    out.mkdir(exist_ok=True, parents=True)
    for name, fields, rows in [
        ("county", ["county", "name"], counties),
        ("municipality", ["municipality", "name", "source_county"], towns),
    ]:
        with (out / (name + ".csv")).open("w", encoding="utf-8", newline="") as f:
            writer = csv.writer(f, lineterminator="\n")
            writer.writerow(fields + ["cs137_aesd_kbq_m2"])
            writer.writerows(rows)


if __name__ == "__main__":
    save(Path(sys.argv[1]), Path(sys.argv[2]))
