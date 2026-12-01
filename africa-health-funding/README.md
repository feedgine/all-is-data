# Who wired Africa's clinics · 80 years of US and UN health funding

**Issue 03 of all-is-data** · Feedgine (Julia Malinina)

**[Open the piece](https://feedgine.github.io/all-is-data/africa-health-funding/)**

## Statement

Africa is drawn here with no outline, only clinics: 96,395 geolocated public health facilities, each linked to its country. Above the continent sit the funders. The United States and the United Nations appear in the year each channel opened and send a pulse into sub-Saharan Africa for as long as it runs. In 2025 some of those lines go red.

The map has no clock of its own. Not one of the 98,745 facilities in the inventory carries an opening date, so the time axis belongs to the money, not the buildings. The clinics stay grey until 2019, the year they were first counted in one place, and then light up outward from Nairobi, where the inventory was built. A second clock runs in green: the month each country's clinics appeared on OpenStreetMap, which is when a volunteer mapped them, not when they opened.

## What the piece shows

| Layer | Data | Note |
|---|---|---|
| Facility dots | 96,395 geolocated rows, coloured by level (health post, health centre, provincial and central hospital) | 2,350 rows have no coordinates and are not drawn |
| Country hubs | 49 countries, sized by facility count, placed at the median facility position | Nigeria 20,807 and DR Congo 14,586 lead |
| Funder hubs | USAID, PEPFAR, President's Malaria Initiative, UNICEF, WHO, UNFPA, UNAIDS, Gavi, Global Fund, Africa CDC | Shown from their start year |
| Funding lines | Channels into sub-Saharan Africa as a whole | Not grants to single countries |
| Green rings | Health facilities on OpenStreetMap per country, monthly since 2008 | When a clinic was mapped, not when it opened |

## Money first, maps later

A second chart sets the mapping curve against the funding milestones. Funding channels opened years before anyone could see where the clinics were: the Global Fund (2002) and PEPFAR (2003) predate the OpenStreetMap history by five or six years. By 2019, when the inventory was published, 23,073 facilities were mapped, about a quarter of it. Mapping grew steadily, about 2,400 to 4,400 facilities a year since 2013, with no jump during Ebola (2014) or COVID-19 (2020). The visible jumps are single-country bulk uploads (Mali 2013, Burundi 2018, Nigeria 2020, Uganda 2023).

## How it sounds

Live in the browser (Web Audio), off until you press **Sound on**. Every sound is triggered by something drawn on screen in the same frame.

| Sound | Triggered by |
|---|---|
| Tone (A minor pentatonic) | A funder appearing in its founding year |
| Quiet held low note | A funding channel that is open; it stops when the channel closes |
| Noise burst | A channel cut: USAID shut on 1 July 2025, US support to Gavi in 2025 |
| Pluck, pitch = latitude, pan = longitude | A country gaining facilities on OpenStreetMap that month; bigger uploads ring longer. Busy months are grouped: 1–3 voices per frame, at most about 12 a second |
| High noise tick | Facilities removed from OpenStreetMap |
| Silence | A country with no change; the years before 2008 with no map history |
| Breath (filtered noise) | The undated 2019 inventory lighting up |
| Chord (A, E, A, C) | The inventory complete: 98,745 facilities counted |
| Drone, two beating tones near 55 Hz | The whole map; the beating speeds up with the share of the inventory still missing from OpenStreetMap |

## The absent data

- 98,745 facilities with no opening date
- 30,448 with no owner recorded
- 2,350 with no coordinates
- 7 of 53 African countries published an open facility list in 2020 (South et al.)
- North Africa is outside this sub-Saharan inventory

## About the data

See [`data/README.md`](data/README.md). This issue publishes the finished piece and its notes, without the build tooling.

## Licence

Text and images: [CC BY 4.0](../LICENSE-CONTENT.md), credit *Julia Malinina, all-is-data*. Page code: [MIT](../LICENSE). Data stays under its publisher's terms; OpenStreetMap data © OpenStreetMap contributors, ODbL.
