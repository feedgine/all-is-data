"""Turn data/osm_raw/<ISO3>.json (ohsome v2 count responses) into osm_history.csv.

Output columns: i = ISO3, m = month index from Jan 2008, n = facilities on OSM that month.
The parser looks for any list of records that pair a date with a number, so it copes with
small changes in the response layout. Check the printed totals before publishing.
Usage: python3 src/build_osm.py
"""
import json, os, re, sys
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.dirname(here)
raw = os.path.join(root, "data", "osm_raw")
DATE = re.compile(r"^(\d{4})-(\d{2})")

def series(node):
    """Return [(year, month, value)] from the first dated numeric series found.
    Handles both a list of records and the v2 column layout {"timestamp": [...], "value": [...]}."""
    if isinstance(node, dict):
        ts = next((v for v in node.values() if isinstance(v, list) and v and all(isinstance(x, str) and DATE.match(x) for x in v)), None)
        vs = next((v for v in node.values() if isinstance(v, list) and v and all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in v)), None)
        if ts and vs and len(ts) == len(vs):
            return [(int(DATE.match(d).group(1)), int(DATE.match(d).group(2)), n) for d, n in zip(ts, vs)]
    if isinstance(node, list) and node and all(isinstance(x, dict) for x in node):
        out = []
        for x in node:
            d = next((v for v in x.values() if isinstance(v, str) and DATE.match(v)), None)
            n = next((v for k, v in x.items() if isinstance(v, (int, float)) and not isinstance(v, bool)), None)
            if d is not None and n is not None:
                y, m = DATE.match(d).groups(); out.append((int(y), int(m), n))
        if out:
            return out
    if isinstance(node, dict):
        node = list(node.values())
    if isinstance(node, list):
        for x in node:
            s = series(x)
            if s:
                return s
    return None

rows, total = ["i,m,n"], {}
for f in sorted(os.listdir(raw)):
    if not f.endswith(".json"):
        continue
    iso = f[:-5]
    s = series(json.load(open(os.path.join(raw, f))))
    if not s:
        print("no series found in", f); continue
    for y, m, n in s:
        idx = (y - 2008) * 12 + (m - 1)
        if idx >= 0:
            rows.append(f"{iso},{idx},{round(n)}")
            total[idx] = total.get(idx, 0) + round(n)
    print(f"{iso}: {len(s)} months, latest {round(s[-1][2])}")
open(os.path.join(root, "osm_history.csv"), "w").write("\n".join(rows))
if total:
    last = max(total)
    print(f"\nAll countries, latest month: {total[last]:,} facilities on OSM. Wrote osm_history.csv")
