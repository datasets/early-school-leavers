"""Build early leavers from education and training by European country since 1992, from Eurostat table edat_lfse_14
(Early leavers from education and training by labour status), via Eurostat's JSON-stat API: the share of
18 to 24 year olds who have at most lower secondary education and are not in education or training, for everyone,
men and women.

Writes data/early-school-leavers.csv: one row per country (or EU/euro-area aggregate) and year, with Eurostat's
flags (b break in series, d definition differs, u low reliability). Standard library only.
Run: python3 scripts/build.py
"""
import csv
import json
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
URL = ("https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/edat_lfse_14"
       "?wstatus=POP&age=Y18-24&unit=PC&lang=en")
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
COL = {"T": "early_leavers", "M": "early_leavers_men", "F": "early_leavers_women"}


def main():
    req = urllib.request.Request(URL, headers={"User-Agent": UA})
    d = json.loads(urllib.request.urlopen(req, timeout=300).read())
    ids, size = d["id"], d["size"]
    assert ids == ["freq", "sex", "wstatus", "age", "unit", "geo", "time"], ids
    cats = {k: sorted(d["dimension"][k]["category"]["index"].items(), key=lambda kv: kv[1]) for k in ids}
    labels = d["dimension"]["geo"]["category"]["label"]
    status = d.get("status", {})
    rows = {}
    for flat, v in d["value"].items():
        i, idx = int(flat), []
        for n in reversed(size):
            idx.append(i % n)
            i //= n
        key = {k: cats[k][j][0] for k, j in zip(ids, reversed(idx))}
        geo, year = key["geo"], int(key["time"])
        row = rows.setdefault((geo, year), {"geo": geo, "country": labels[geo], "aggregate": "true" if geo.startswith(("EU", "EA")) else "false",
                                            "year": year, "flags": set()})
        row[COL[key["sex"]]] = f"{v:g}"
        row["flags"].update(status.get(flat, ""))
    out = sorted(rows.values(), key=lambda r: (r["aggregate"] == "true", r["country"], r["year"]))
    assert len({r["geo"] for r in out if r["aggregate"] == "false"}) >= 30
    with open(ROOT / "data" / "early-school-leavers.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["geo", "country", "aggregate", "year", *COL.values(), "flags"])
        for r in out:
            w.writerow([r["geo"], r["country"], r["aggregate"], r["year"], *(r.get(c, "") for c in COL.values()), "".join(sorted(r["flags"]))])
    print(f"{len(out)} rows, {len({r['geo'] for r in out})} areas, {min(r['year'] for r in out)}..{max(r['year'] for r in out)}")


if __name__ == "__main__":
    main()
