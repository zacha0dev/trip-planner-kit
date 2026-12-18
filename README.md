# trip-planner-kit

Plan a road trip with an AI agent: ideas that fit your group, the rules that would ruin it
(pets, closures), the weather along the drive, and a map you can share. Free sources only.

![Rain along the route, stepped through in 12-hour slices](site/preview.png)

## What's here

| Folder | What it is |
|---|---|
| `skills/plan-trip/` | The whole flow for an agent: ask, ideas, rules check, weather, plan, share |
| `skills/trip-weather/` | Forecasts, rain timing along the route, and the map page |
| `templates/` | Trip brief, itinerary, cold camping with dogs packing list, weather go/no-go |
| `examples/` | A sample trip run start to finish (made up) |
| `scripts/` | Pull the NWS rain forecast onto a grid; make state outlines for the map |
| `site/` | The radar-style map page (GitHub Pages) |

## Use it

**Claude Code**: copy `skills/*` into your project's `.claude/skills/`, then ask
"plan a long-weekend camping trip in the mountains, we have a dog".

**Other agents and AI browsers**: point them at `llms.txt`, or paste a skill file into the chat.

**Just the map**: enable GitHub Pages on `site/`, edit the route and stops in `site/index.html`,
and refresh the data:

```
python scripts/rain_grid.py --bbox=-91,25,-75,37.5 --start 2026-12-22T19:00-05:00 \
  --slices 6 --out site/data/timeline.json --agent "trip-planner-kit (you@example.com)"
```

## Data and credits

- Forecasts: National Weather Service (api.weather.gov) and NOAA Weather Prediction Center. US Government, public domain.
- Days 7-16: Open-Meteo (open-meteo.com), CC BY 4.0, free for non-commercial use.
- State outlines: us-atlas (ISC), from the US Census Bureau.

Forecasts change. The map is a snapshot of when it was pulled, and amounts between sample points
are blended. For safety decisions, use official NWS alerts.

## Roadmap

- Route and dates from the link (`?route=Orlando,Atlanta,Asheville&dates=03-06..03-08`), pulled live in the browser
- GitHub Action that refreshes the data every 6 hours
- More templates: beach weekend, festival trip, flights + rental car

MIT license.
