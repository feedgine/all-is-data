"""Build facilities.csv and the country hub list for africa-health-funding.

Input: df_who_sites.rda from the afrihealthsites R package
(https://github.com/afrimapr/afrihealthsites, data/df_who_sites.rda), which holds the
WHO + KEMRI-Wellcome public facility inventory (Maina et al. 2019, 98,745 rows).
Needs: pip install rdata pandas
Usage: python build_data.py path/to/df_who_sites.rda out_dir
Writes out_dir/facilities.csv (x=lon*100, y=lat*100, t=tier 0-4, c=country index)
and out_dir/countries.json (pasted into index.html as const C).
"""
import json, sys, warnings
import pandas as pd, rdata
warnings.filterwarnings("ignore")
src, out = sys.argv[1], sys.argv[2]
d = rdata.conversion.convert(rdata.parser.parse_file(src))["df_who_sites"]
d["Lat"] = pd.to_numeric(d["Lat"], errors="coerce")
d["Long"] = pd.to_numeric(d["Long"], errors="coerce")
tiers = {"Tier1 health post": 1, "Tier2 health center": 2,
         "Tier3 provincial hospital": 3, "Tier4 central hospital": 4}
d["t"] = d["Tier_name"].map(tiers).fillna(0).astype(int)
countries = d["Country"].value_counts().index.tolist()
ci = {c: i for i, c in enumerate(countries)}
g = d.dropna(subset=["Lat", "Long"])
g = g[(g.Long > -30) & (g.Long < 65) & (g.Lat > -40) & (g.Lat < 30)]
rows = ["x,y,t,c"] + [f"{round(a*100)},{round(b*100)},{t},{ci[c]}"
                      for a, b, t, c in zip(g.Long, g.Lat, g.t, g.Country)]
open(f"{out}/facilities.csv", "w").write("\n".join(rows))
hubs = []
for c in countries:
    s, sg = d[d.Country == c], g[g.Country == c]
    hubs.append({"n": c, "k": int(len(s)), "x": round(float(sg.Long.median()), 2),
                 "y": round(float(sg.Lat.median()), 2), "h": int((s.t >= 3).sum())})
json.dump(hubs, open(f"{out}/countries.json", "w"), separators=(",", ":"))
print(f"{len(g)} plotted of {len(d)}; {len(hubs)} countries; owner blank {d.Ownership.isna().sum()}")
