"""Sample the NWS hourly rain forecast on a grid and add it up in 12-hour slices.

Free, no key: api.weather.gov (US only). Asks politely: identify yourself in --agent.

    python scripts/rain_grid.py --bbox=-91,25,-75,37.5 --start 2026-12-22T19:00-05:00 \
        --slices 6 --out site/data/timeline.json --agent "trip-planner-kit (you@example.com)"

Output: {"windows": [[key, label, iso_start], ...], "pts": [[lat, lon, [[inches, pop%], ...]], ...]}
A slice with under 6 hours of forecast data is null (the NWS forecast runs about 7 days).
"""
import argparse, json, re, time, urllib.request, concurrent.futures as cf
from datetime import datetime, timedelta

ap = argparse.ArgumentParser()
ap.add_argument('--bbox', required=True, help='west,south,east,north in degrees')
ap.add_argument('--start', required=True, help='ISO start of the first slice, with offset')
ap.add_argument('--slices', type=int, default=6, help='number of 12-hour slices')
ap.add_argument('--step', type=float, default=0.5, help='grid spacing in degrees (checkerboard)')
ap.add_argument('--out', required=True)
ap.add_argument('--agent', default='trip-planner-kit (github.com/zacha0dev)')
a = ap.parse_args()
UA = {'User-Agent': a.agent, 'Accept': 'application/geo+json'}

def get(u):
    for _ in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=25) as r:
                return json.load(r)
        except Exception as e:
            if getattr(e, 'code', 0) == 404:
                return None  # over open water or outside the US
            time.sleep(1.5)
    return None

def span(vt):
    s, dur = vt.split('/')
    t = datetime.fromisoformat(s)
    m = re.match(r'P(?:(\d+)D)?T?(?:(\d+)H)?', dur)
    return t, t + timedelta(hours=int(m.group(1) or 0) * 24 + int(m.group(2) or 0))

w, s, e, n = map(float, a.bbox.split(','))
st = a.step
pts = []
i = 0
la = s
while la <= n + 1e-9:
    lo, j = w, 0
    while lo <= e + 1e-9:
        if (i + j) % 2 == 0:
            pts.append((round(la, 3), round(lo, 3)))
        lo += st; j += 1
    la += st; i += 1

def one(p):
    m = get(f'https://api.weather.gov/points/{p[0]},{p[1]}')
    if not m:
        return None
    g = get(m['properties']['forecastGridData'])
    if not g:
        return None
    pr = g['properties']
    return p, pr.get('quantitativePrecipitation', {}).get('values', []), pr.get('probabilityOfPrecipitation', {}).get('values', [])

start = datetime.fromisoformat(a.start)
wins = [start + timedelta(hours=12 * k) for k in range(a.slices)]
out = {'windows': [[f's{k}', ('day' if t.hour == 7 else 'night'), t.isoformat()] for k, t in enumerate(wins)], 'pts': []}

with cf.ThreadPoolExecutor(12) as ex:
    for r in ex.map(one, pts):
        if not r:
            continue
        (la, lo), q, pop = r
        row = []
        for ws in wins:
            we = ws + timedelta(hours=12)
            tot = cov = 0.0
            for v in q:
                b0, b1 = span(v['validTime'])
                ov = (min(b1, we) - max(b0, ws)).total_seconds() / 3600
                if ov > 0 and v['value'] is not None:
                    tot += v['value'] * ov / ((b1 - b0).total_seconds() / 3600); cov += ov
            pp = [v['value'] for v in pop if v['value'] is not None and (min(span(v['validTime'])[1], we) - max(span(v['validTime'])[0], ws)).total_seconds() > 0]
            row.append([round(tot / 25.4, 2) if cov >= 6 else None, max(pp) if pp else None])
        out['pts'].append([la, lo, row])

json.dump(out, open(a.out, 'w'), separators=(',', ':'))
print(f'{len(pts)} points tried, {len(out["pts"])} with data -> {a.out}')
