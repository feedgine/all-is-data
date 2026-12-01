"""Fetch monthly counts of health facilities on OpenStreetMap, per country, 2008 to now.

Uses the ohsome API v2 (HeiGIT), which needs a free key: https://account.heigit.org/signup
Run on your Mac (not in Claude's sandbox, which can't reach the API):

    export OHSOME_API_KEY=your-key
    python3 src/fetch_osm_history.py

Reads src/boundaries.json (49 countries, simplified borders from datasets/geo-countries,
Natural Earth, public domain). Saves one raw JSON per country to data/osm_raw/<ISO3>.json.
Countries already saved are skipped, so you can re-run after an error.
Standard library only.
"""
import json, os, sys, time, urllib.request, urllib.error

URL = "https://api.heigit.org/ohsome-api/v2/stats/features/count.json"
FILTER = ("(amenity in (hospital, clinic, doctors) or "
          "healthcare in (hospital, clinic, centre, health_post)) "
          "and (geometry:point or geometry:polygon)")
START, END = "2008-01-01", time.strftime("%Y-%m-01")

here = os.path.dirname(os.path.abspath(__file__))
root = os.path.dirname(here)
out_dir = os.path.join(root, "data", "osm_raw")
os.makedirs(out_dir, exist_ok=True)
key = os.environ.get("OHSOME_API_KEY")
if not key:
    sys.exit("Set OHSOME_API_KEY first (free key: https://account.heigit.org/signup)")

bounds = json.load(open(os.path.join(here, "boundaries.json")))
failed = []
for iso, b in bounds.items():
    path = os.path.join(out_dir, f"{iso}.json")
    if os.path.exists(path):
        continue
    body = json.dumps({"filter": FILTER, "aoi": b["geometry"],
                       "time": {"start": START, "end": END, "interval": "P1M"}}).encode()
    req = urllib.request.Request(URL, data=body, method="POST", headers={
        "Authorization": key, "Content-Type": "application/json", "Accept": "application/json"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=300) as r:
                data = r.read()
            open(path, "wb").write(data)
            print(f"ok   {iso} {b['name']}")
            break
        except urllib.error.HTTPError as e:
            msg = e.read().decode(errors="replace")[:400]
            print(f"HTTP {e.code} {iso}: {msg}")
            if e.code in (400, 401, 403):
                failed.append(iso)
                if e.code in (401, 403):
                    sys.exit("Key refused. Check OHSOME_API_KEY.")
                break
            time.sleep(10 * (attempt + 1))
        except Exception as e:
            print(f"err  {iso}: {e}")
            time.sleep(10 * (attempt + 1))
    else:
        failed.append(iso)
    time.sleep(1)

print(f"\nDone. Saved {len(os.listdir(out_dir))} of {len(bounds)} countries in data/osm_raw/.")
if failed:
    print("Failed:", " ".join(failed))
