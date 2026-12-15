"""DAT track: inspect field structure of downloaded raw samples (read-only).
Run: python3 -I scripts/collection/DAT_inspect_samples.py <path to data/raw/DAT>"""
import csv, json, os, sys, zipfile, collections, re
root = sys.argv[1]
def p(*a): print(*a)
# Amazon LMRRC
r = json.load(open(os.path.join(root, 'amazon_lmrrc/new_route_data.json')))
k = next(iter(r)); v = r[k]
p('AMAZON routes:', len(r), 'route keys:', list(v.keys()))
s = next(iter(v['stops'].values())); p('  stop keys:', list(s.keys()))
p('  stations:', collections.Counter(x['station_code'] for x in r.values()))
p('  stops/route mean:', sum(len(x['stops']) for x in r.values())/len(r))
pk = json.load(open(os.path.join(root, 'amazon_lmrrc/new_package_data.json')))
rk = next(iter(pk)); st = next(iter(pk[rk].values())); p('  package keys:', list(next(iter(st.values())).keys()))
# LaDe
with open(os.path.join(root, 'lade/delivery_jl.csv'), newline='') as f:
    rd = csv.DictReader(f); rows = list(rd)
p('LADE delivery_jl rows:', len(rows), 'cols:', rd.fieldnames)
p('  sample:', rows[0])
p('  couriers:', len({x['courier_id'] for x in rows}))
# Meituan
with open(os.path.join(root, 'meituan_tsl/dispatch_waybill_meituan.csv'), newline='') as f:
    rd = csv.DictReader(f); rows = list(rd)
p('MEITUAN dispatch_waybill rows:', len(rows), 'cols:', rd.fieldnames); p('  sample:', rows[0])
# Grubhub
g = os.path.join(root, 'grubhub_mdrplib')
for fn in sorted(os.listdir(g)):
    lines = open(os.path.join(g, fn)).read().splitlines()
    p('GRUBHUB', fn, 'lines:', len(lines), '| head:', lines[:2])
# EVRP
e = os.path.join(root, 'evrp_wcci2020/extracted/E-n22-k4.evrp')
p('EVRP E-n22-k4 header:', open(e).read().splitlines()[:14])
# VED static xlsx (parse sharedStrings + sheet1 minimal)
z = zipfile.ZipFile(os.path.join(root, 'ved/VED_Static_Data_PHEV_EV.xlsx'))
ss = re.findall(r'<t[^>]*>(.*?)</t>', z.read('xl/sharedStrings.xml').decode())
p('VED static PHEV/EV strings (first 40):', ss[:40])
# BBMP wards
gj = json.load(open(os.path.join(root, 'bbmp_wards_datameet/BBMP.geojson')))
p('BBMP features:', len(gj['features']), 'props:', list(gj['features'][0]['properties'].keys()))
p('  sample props:', gj['features'][0]['properties'])
# OSM chargers
o = json.load(open(os.path.join(root, 'osm_charging_blr/overpass_charging_bengaluru.json')))
el = o['elements']; p('OSM charging_station elements in bbox:', len(el), 'osm_base:', o['osm3s'].get('timestamp_osm_base'))
tags = collections.Counter(t for x in el for t in x.get('tags', {}))
p('  common tags:', tags.most_common(25))
p('  operators:', collections.Counter(x.get('tags', {}).get('operator', 'NA') for x in el).most_common(12))
