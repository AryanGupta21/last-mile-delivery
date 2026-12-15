"""From root run python3 -I scripts/collection/blr_verify.py with pdftotext available."""
import csv,json,statistics,subprocess,re
from pathlib import Path
root=Path('data/raw/BLR')
def rows(name):
    with open('data/secondary/BLR_'+name+'.csv') as f:
        return list(csv.DictReader(f))
def pdf(pattern):
    return subprocess.check_output(['pdftotext','-layout',str(next(root.glob(pattern+'*/*.pdf'))),'-']).decode()
tom=json.loads(next(root.glob('tom*/*decoded*')).read_text())['CityBentoBox']['currentData']
hourly=rows('hourly_speed_profile')
assert len(hourly)==288
for r in hourly:
    p,day,h=r['parameter'].rsplit('_',2)
    a=tom['metro' if 'metro' in r['vehicle_or_entity'] else 'center']['all']
    sample=[x[dict(avg_speed='v',congestion_level='c',freeflow_speed='fv')[p]] for x in a['weekHour'] if int(x['time'].split('-')[1])==int(h[1:]) and (x['time'].split('-')[0] in ('SATURDAY','SUNDAY'))==(day=='weekend')]
    assert len(sample)==(2 if day=='weekend' else 5)
    assert round(statistics.mean(sample),1)==float(r['value'])
print('All hourly averages matched',tom['center']['all']['base'])
imd=pdf('imd')
clim=[r for r in rows('climate') if r['source_id']=='BLR-029']
values=[]
for line in imd.splitlines():
    if re.match(r'^\s*[A-Z][a-z]{2}\s+\d+\.\d',line):
        t=list(map(float,line.split()[1:]))
        values.extend([t[1],t[0],t[2],t[3],t[5]])
assert [1077.6,29.8]+values==[float(r['value']) for r in clim] and '1077.6' in imd
reg=pdf('trans')
for r in rows('city_profile'):
    if r['source_id']=='BLR-004':assert r['value'] in reg or r['value']==str(round(8460747/12378317*100,1))
assert '1,00,150' in pdf('lok') and '91,693' in pdf('lok')
print('IMD, vehicle totals and EV registration checks passed')
