"""Make small US state outlines for the map, clipped to your area.

Needs the us-atlas states file converted to GeoJSON (see README) and shapely:

    npm pack us-atlas@3.0.1 topojson-client@3.1.0   # then extract both
    node -e "const tc=require('./topojson-client/package/dist/topojson-client.js'),t=require('./us-atlas/package/states-10m.json');console.log(JSON.stringify(tc.feature(t,t.objects.states)))" > states_raw.json
    python scripts/state_outlines.py --bbox=-93,23.5,-73,39.5 states_raw.json site/data/states.json
"""
import argparse, json
from shapely.geometry import shape, mapping, box

ap = argparse.ArgumentParser()
ap.add_argument('--bbox', required=True)
ap.add_argument('src'); ap.add_argument('out')
a = ap.parse_args()
B = box(*map(float, a.bbox.split(',')))

def rnd(x):
    return [round(x[0], 3), round(x[1], 3)] if isinstance(x[0], (int, float)) else [rnd(y) for y in x]

feats = []
for f in json.load(open(a.src))['features']:
    g = shape(f['geometry']).buffer(0).intersection(B).simplify(0.01, preserve_topology=True)
    if not g.is_empty:
        m = mapping(g)
        feats.append({'type': 'Feature', 'properties': {'n': f['properties']['name']}, 'geometry': {'type': m['type'], 'coordinates': rnd(m['coordinates'])}})
json.dump({'type': 'FeatureCollection', 'features': feats}, open(a.out, 'w'), separators=(',', ':'))
print(len(feats), 'states ->', a.out)
