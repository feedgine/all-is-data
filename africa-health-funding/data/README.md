# Data sources

## Facilities (`../facilities.csv`)

WHO + KEMRI-Wellcome Trust Research Programme inventory of public health facilities in sub-Saharan Africa:
Maina J, Ouma PO, Macharia PM, et al. *A spatial database of health facilities managed by the public health sector in sub Saharan Africa.* Scientific Data 6, 134 (2019). https://doi.org/10.1038/s41597-019-0142-2

Read from the copy in the afrihealthsites R package (`data/df_who_sites.rda`): https://github.com/afrimapr/afrihealthsites

`facilities.csv` keeps only position and level: `x` = longitude × 100, `y` = latitude × 100, `t` = level (0 unclassified, 1 health post, 2 health centre, 3 provincial hospital, 4 central hospital), `c` = country index into the hub list in `index.html`. Facility names and owners are not included.

## Open-data context

South A, Dicko A, Herringer M, et al. *A reproducible picture of open access health facility data in Africa and R tools to support improvement.* Wellcome Open Research 5:157 (2021). https://wellcomeopenresearch.org/articles/5-157

## Funding timeline

- PEPFAR and USAID changes, FY2026 appropriations: KFF, https://www.kff.org/global-health-policy/the-trump-administrations-foreign-aid-review-status-of-pepfar/
- USAID shutdown on 1 July 2025: Center for Global Development, https://www.cgdev.org/sites/default/files/analyzing-usaid-program-disruptions-implications-pepfar-programming-and-beneficiaries.pdf
- Development assistance for health, 2025 cuts: IHME Financing Global Health 2025, https://www.eurekalert.org/news-releases/1091210
- 2025–2026 changes by funder: Think Global Health, https://www.thinkglobalhealth.org/article/the-state-of-global-health-funding-october-2026
- Africa CDC launch: African Union, https://au.int/sw/node/32016

## Founding dates (checked 2026-12-01)

UNICEF 11 Dec 1946 (https://www.unicef.org/who-we-are/history) · WHO constitution in force 7 Apr 1948 (https://www.who.int/about/history) · USAID Nov 1961 (https://www.congress.gov/crs-product/IF10261) · UNFPA operations 1969 (https://www.unfpa.org/frequently-asked-questions-about-unfpa) · Alma-Ata Declaration 12 Sep 1978 (https://www.who.int/teams/social-determinants-of-health/declaration-of-alma-ata) · Bamako Initiative Sep 1987 (https://documents1.worldbank.org/curated/en/137131468772452958/pdf/269540Bamako0Increasing0clients0power.pdf) · UNAIDS operational Jan 1996 (https://unaidspcbngo.org/about/un-and-unaids/) · Gavi Jan 2000 (https://www.gavi.org/about-us/our-impact/facts-and-figures) · Global Fund Jan 2002 (https://www.theglobalfund.org/en/about-the-global-fund/history-of-the-global-fund/) · PEPFAR announced Jan 2003, law 27 May 2003 (https://www.bushcenter.org/publications/celebrating-22-years-of-the-presidents-emergency-plan-for-aids-relief) · PMI Jun 2005 (https://georgewbush-whitehouse.archives.gov/infocus/malaria/)

## Mapping timeline (`../osm_history.csv`)

Monthly count of health facilities on OpenStreetMap per country since January 2008, from the ohsome API v2 (HeiGIT), https://docs.ohsome.org/ohsome-api/v2/
Filter: `(amenity in (hospital, clinic, doctors) or healthcare in (hospital, clinic, centre, health_post)) and (geometry:point or geometry:polygon)`, inside simplified country borders (datasets/geo-countries, Natural Earth, public domain).
Columns: `i` = ISO3, `m` = month index from Jan 2008, `n` = count. OSM includes private facilities and doctors, so a country's count can exceed the public inventory.
Map data © OpenStreetMap contributors, available under the Open Database Licence (ODbL), https://www.openstreetmap.org/copyright

## Rebuilding the data (raw files are not committed)

The page loads two small derived files that are committed: `../facilities.csv` and `../osm_history.csv`. The raw inputs stay out of the repo.

1. Facilities: download `data/df_who_sites.rda` from https://github.com/afrimapr/afrihealthsites, then `pip install rdata pandas` and run `python3 src/build_data.py path/to/df_who_sites.rda .` (writes `facilities.csv` and `countries.json`; paste the country list into `index.html` as `const C`).
2. Mapping timeline: get a free key at https://account.heigit.org/signup, then
   `export OHSOME_API_KEY=your-key`, `python3 src/fetch_osm_history.py` (saves raw JSON to `data/osm_raw/`, not committed) and `python3 src/build_osm.py` (writes `osm_history.csv`).
