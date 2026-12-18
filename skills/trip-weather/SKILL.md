---
name: trip-weather
description: Weather for a trip - day-by-day forecasts for the destinations, rain timing along the drive in 12-hour slices, and a radar-style map page. Free sources only (NWS, NOAA WPC, Open-Meteo). Use for "what's the weather for my trip", "when should I leave", "will it rain on the drive", "show me the storm on a map".
---

# Trip weather

## Sources (all free, no key)

| Need | Source | Notes |
|---|---|---|
| 7-day forecast for a point | `api.weather.gov/points/{lat},{lon}` -> `forecast` | US only. Send a User-Agent that names you. |
| Hourly rain and rain chance | same point -> `forecastGridData` (`quantitativePrecipitation`, `probabilityOfPrecipitation`) | mm per period; about 7 days out |
| Big-picture rain totals | NOAA WPC: `wpc.ncep.noaa.gov/qpf/` images, `wpc.ncep.noaa.gov/kml/qpf/` contours | Day 1-7, 48-hour blocks for days 4-7 |
| Days 7-16 | `api.open-meteo.com/v1/forecast` with `models=ecmwf_ifs025,gfs_seamless` | Free for non-commercial use, daily request limit; show both models |
| Current radar | `radar.weather.gov/ridge/standard/<REGION>_0.gif` | Only useful once the storm is happening |

## Steps

1. **Destinations, day by day**: NWS `forecast` for each place. Table: day, high/low, rain chance, words.
2. **Beyond 7 days**: Open-Meteo, Euro and US side by side. If they disagree, say so.
3. **Rain along the route**: `scripts/rain_grid.py` with a box around the route and the trip's start time.
   It writes `site/data/timeline.json` (rain per 12 hours on a half-degree grid).
4. **Map page**: edit the route, stops and labels in `site/index.html`, put `states.json` for the area
   in `site/data/` (`scripts/state_outlines.py`), and open it. Each slice is a button; tap shows amounts.
5. **The answer**: when to leave, which days are dry, how cold at night. The map backs it up; it isn't the answer.

## Explaining it (people get confused here)

- A **total** map adds every slice together, so the whole area looks covered at once. Show **time slices** first.
- Use words with numbers: light, moderate, heavy, very heavy, plus inches.
- Say "estimate" for anything beyond the NWS 7 days or blended between sample points.
- Radar shows rain now; a storm 5 days out needs forecast maps, not radar.
