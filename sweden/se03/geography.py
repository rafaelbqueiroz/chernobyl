"""Rebuild separate population-weighted county estimates without health inputs."""

import csv, hashlib, json, sys
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent
SCB = "https://api.scb.se/OV0104/v1/doris/en/ssd/BE/BE0101/BE0101A/BefolkningNy"
DIGEST = {
    "municipality.csv": "2d3de092297dc09b0ffb81ffcc5ace3f3d5b3c4dedfefa3bd6c887253e142c52",
    "pop1985": "ff496c2f70167a4879bfaf7cd18e97701375247bccf31bdececb0947e5e6e6e5",
    "cnt1985": "906f6f556ee8ddb4d14b0620e78fa28317c62f7a349469754487d65cadbb64fa",
}
SPLITS = {
    "0181": ["0140"],
    "0380": ["0330"],
    "0480": ["0461", "0488"],
    "1490": ["1443"],
    "1880": ["1814"],
}


def checked(path):
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != DIGEST[path.name]:
        raise ValueError(f"Review changed input {path.name}")
    return raw


def population(path, codes):
    if not path.exists():
        axes = {"Region": codes, "ContentsCode": ["BE0101N1"], "Tid": ["1985"]}
        body = {
            "query": [
                {"code": k, "selection": {"filter": "item", "values": v}}
                for k, v in axes.items()
            ],
            "response": {"format": "json-stat2"},
        }
        with urlopen(
            Request(
                SCB, json.dumps(body).encode(), {"Content-Type": "application/json"}
            ),
            timeout=120,
        ) as r:
            path.write_bytes(r.read())
    d = json.loads(checked(path))
    return {
        k: d["value"][i]
        for k, i in d["dimension"]["Region"]["category"]["index"].items()
    }


def rebuild(folder):
    rows = list(
        csv.DictReader(checked(folder / "municipality.csv").decode().splitlines())
    )
    cs = {r["municipality"]: float(r["cs137_aesd_kbq_m2"]) for r in rows}
    old = {r["municipality"]: r["source_county"] for r in rows}
    if {k for k in cs if k[:2] != old[k]} != {"0331"} or old["0331"] != "19":
        raise ValueError("Unexpected mapping")
    pop = population(folder / "pop1985", list(cs))
    codes = sorted(set(old.values()))
    cnt = population(folder / "cnt1985", ["00"] + codes)
    if {k for k, v in pop.items() if not v} != {c for a in SPLITS.values() for c in a}:
        raise ValueError("Unexpected municipality coverage")
    for parent, kids in SPLITS.items():
        if any(k[:2] != parent[:2] for k in kids):
            raise ValueError("Cross-county split")
    out = []
    for c in codes:
        source = sum(v for k, v in pop.items() if v and old[k] == c)
        keys = [k for k, v in pop.items() if v and k[:2] == c]
        weight = sum(pop[k] for k in keys)
        if source != cnt[c] or weight != cnt[c] + pop["0331"] * (
            (c == "03") - (c == "19")
        ):
            raise ValueError("Failed population check")

        def avg(fn):
            return round(
                sum(
                    pop[k] * fn([cs[k]] + [cs[j] for j in SPLITS.get(k, [])])
                    for k in keys
                )
                / weight,
                6,
            )

        out.append([c, source, weight, avg(min), avg(max)])
    if sum(r[2] for r in out) != cnt["00"]:
        raise ValueError("National mismatch")
    with (ROOT / "aligned.csv").open("w") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(
            "county original_population aligned_population lower_kbq_m2 upper_kbq_m2".split()
        )
        w.writerows(out)


if __name__ == "__main__":
    rebuild(Path(sys.argv[1]))
