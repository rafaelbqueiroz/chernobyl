"""Derive administrative shared-edge graph from two independently generalized GISCO layers."""

from pathlib import Path
import json, csv, sys, hashlib
from shapely.geometry import shape

ROOT = Path(__file__).parent


def build(path):
    items = json.loads(path.read_text())["features"]
    geos = {
        x["properties"]["NAME_LATN"]: shape(x["geometry"])
        for x in items
        if x["properties"]["CNTR_CODE"] == "SE"
    }
    names = {
        r["county"]: int(r["code"])
        for r in csv.DictReader((ROOT.parent / "counties.csv").read_text().splitlines())
    }
    assert len(names) == 21 and set(names) == set(geos)
    assert all(g.is_valid for g in geos.values())
    return sorted(
        (names[a], names[b])
        for a in names
        for b in names
        if names[a] < names[b]
        and geos[a].boundary.intersection(geos[b].boundary).length > 0
    )


if __name__ == "__main__":
    folder = Path(sys.argv[1])
    graphs = []
    for size in ("01", "03"):
        path = folder / (size + ".json")
        print(size, hashlib.sha256(path.read_bytes()).hexdigest())
        graphs.append(build(path))
    assert graphs[0] == graphs[1]
    print(len(graphs[0]), "shared edges")
    with (ROOT / "edges.csv").open("w") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["county_a", "county_b"])
        w.writerows(graphs[0])
