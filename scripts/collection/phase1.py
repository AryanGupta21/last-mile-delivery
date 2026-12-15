"""Run from project root with python3 -I. Rebuild derived research tables only."""
from pathlib import Path as P
import csv,json,re,statistics,collections,unicodedata,hashlib
import calendar, subprocess, sys
if not P("data/raw/BLR/tomtom_2025/bengaluru_tomtom_decoded.json").is_file() or not P("data/raw/DEM/mdrplib_instances").is_dir():
 raise SystemExit("Local raw archive required. Run python3 -I scripts/check_handoff.py on a clone.")
def read(p):
 with open(p,encoding='utf-8-sig',newline='') as f:
  rows=list(csv.DictReader(f,strict=True))
  assert all(None not in r and None not in r.values() for r in rows),p
  return rows
def write(p,rows):
 with open(p,'w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def merge(pattern):
 return [r for p in sorted(P().glob(pattern)) for r in read(p)]
def norm(s):
 return re.sub('[^a-z0-9]','',unicodedata.normalize('NFKD',s.lower()))
def doi(s):return re.sub('^https?://(dx[.])?doi.org/','',s.strip().lower())
date='2026-12-15'
reg=merge('registry/sources_???.csv')
S={r['source_id']:r for r in reg}
assert len(S)==len(reg)
S['POL-058'].update(publication_date='2024-07',authors_or_org='Sumati Kohli')
for i,url,title,y in [
 ('BLR-035','https://www.livemint.com/industry/retail/flipkart-minutes-pulls-ahead-of-instamart-in-the-quick-commerce-race-report/amp-11787744442310.html','Flipkart Minutes pulls ahead of Instamart in quick-commerce race: report','2026-08'),
 ('BLR-045','https://www.livemint.com/companies/yulu-quick-commerce-dex-bike-ev-rental-delivery-electric-bikes-gig-workers-blinkit-zepto-swiggy-instamart-zypp-zomato/amp-11748341506176.html','How India’s quick commerce boom gave Yulu a second life—and ₹100 crore revenue','2025-05')]:
 S[i].update(url=url,title=title,publication_date=y,source_type='news',authors_or_org='Mint',verification='Selected passages checked',reliability='medium',reliability_notes='Secondary coverage only')
rechecks=json.load(open('scripts/collection/blr_rechecks.json'))
locations={}
for i,q,a,y,t,l,title,url in rechecks:
 locations[i]=l
 S[i].update(title=title,authors_or_org=a,publication_date=y,source_type=t,url=url,reliability='medium' if t!='news' else 'low',verification='Web excerpt only: '+l,reliability_notes='Replacement or corroborating evidence. Original attribution in notes may differ.')
S['BLR-011']['doi']='10.1016/j.jtte.2018.06.008'
new=[
('CHG-077','manufacturer_spec','Zest 2/3 Wheeler Battery Charger','Servotech','','https://www.servotech.in/blog/wp-content/uploads/2026/01/Electric-3-Wheeler-Battery-Charger-1.pdf#page=3','charging efficiency','%','Indexed specification p.3, converter only'),
('MKT-087','news','TVS iQube Range (2026) - ARAI & Autocar Tested Range','Autocar India','','https://www.autocarindia.com/bikes/tvs/iqube/range','earlier 2.2 kWh road test','km','Indexed excerpt, earlier model only'),
('SIM-029','web_page','Dimensions','Google for Developers','','https://developers.google.com/optimization/routing/dimensions','routing constraints','','Dimensions overview'),
('CHG-076','ngo_think_tank_report','India Specific Road Transport Emission Factors','India GHG Program','2015','https://indiaghgp.org/sites/default/files/Road%20Transport%20Technical%20Paper.pdf','combustion','kg CO2/L','Consultation version 1.0, PDF p.25, older fuel mix'),
('MKT-085','manufacturer_spec','Mahindra launches New Treo Zor Electric 3-Wheeler Cargo','Mahindra','2020-10-29','https://www.mahindra.com/news-room/press-release/en/mahindra-launches-new-treo-zor-electric-3-wheeler-cargo','launch specifications','kg; INR','Launch claims, Delhi price includes subsidies'),
('MKT-086','manufacturer_spec','TVS iQube 2.3kWh Electric Scooter: Price, Range, Colour, Image & Specs','TVS Motor','','https://www.tvsmotor.com/electric-scooters/tvs-iqube/tvs-iqube-2-3-kwh-variant-details','IDC range','km; kWh','Indexed specifications only, no field verification')]
for i,t,title,a,y,url,topic,u,n in new:
 assert i not in S
 S[i]=dict(zip(reg[0],[i,t,title,a,'',y,url,'','India',topic,u,'medium',n,'Web evidence reviewed',date]))
S['SIM-029']['geography']='Global'
H=list(read('data/secondary/MKT_vehicle_specs.csv')[0])
write('data/secondary/MKT_launch_specs.csv',[dict(zip(H,[k,'Mahindra Treo Zor',v,'','',u,'manufacturer_claimed',g,'2020','MKT-085',n])) for k,v,u,g,n in [('payload',550,'kg','India','Launch release'),('price_ex_showroom',273000,'INR','Delhi','Starting price after FAME II and state subsidies. Historical only.')]])
write('data/secondary/CHG_combustion.csv',[dict(zip(H,['petrol_combustion','motor gasoline','2.27193','','','kg CO2/L','assumed_in_source','India','2015','CHG-076','PDF p.25. Historical carbon factor. Check actual ethanol blend.']))])
write('data/secondary/CHG_efficiency.csv',[dict(zip(H,['charger_efficiency','Servotech Zest 2/3 wheeler','','90','','%','manufacturer_claimed','India','','CHG-077','Strictly greater than 90%. Converter efficiency only, full wall-to-pack losses unknown.']))])
write('data/secondary/MKT_range_comparison.csv',[dict(zip(H,[k,'TVS iQube 2.2 kWh',v,'','','km',t,'India','','MKT-087','Earlier variant as reported by Autocar. Test loading and year unresolved.'])) for k,v,t in [('range_claimed',75,'manufacturer_claimed'),('range_eco_test',76.4,'experimentally_measured')]])
links={r['url']:r['http_head'] for r in read('reports/url_checks.csv')}
# Index archived Crossref works only, ignoring unparseable responses.
works={}
for p in P('data/raw').glob('*/*rossref*/*.json'):
 try:j=json.loads(p.read_bytes())
 except ValueError:continue
 if not isinstance(j,dict):continue
 m=j.get('message',j)
 if not isinstance(m,dict):continue
 for x in [m]+list(m.values())+m.get('items',[]):
  if isinstance(x,dict) and x.get('DOI') and x.get('title'):works[doi(x['DOI'])]=(x,p)
checks=[];canonical={};reviewed=set()
for i,r in sorted(S.items()):
 d=doi(r['doi']);url=r['url'].strip()
 key=d or url.rstrip('/') or i
 r['same_identifier_as']=canonical.setdefault(key,i) if key in canonical else ''
 canonical.setdefault(key,i)
 r['url_check']='syntax only' if re.match('https?://[^/ ]+',url) else 'unresolved'
 if url in links:r['url_check']='HEAD '+links[url]
 r['metadata_check']='no archived match'
 if d in works:
  x,p=works[d];t=x['title'][0];authors=x.get('author',[])
  names='; '.join((a.get('given','')+' '+a.get('family',a.get('name',''))).strip() for a in authors)
  years=sorted({str(x[k]['date-parts'][0][0]) for k in ['published','published-print','published-online','issued'] if k in x})
  title=norm(t)==norm(r['title']);year=r['publication_date'][:4] in years
  au=bool(authors) and all(norm(a.get('family','?')) in norm(r['authors_or_org']) for a in authors)
  r['metadata_check']='DOI/title/year/surnames matched' if title and year and au else 'inspect differences'
  checks.append(dict(source_id=i,doi=d,title_match=title,year_match=year,surnames_present=au,registered_title=t,registered_authors=names,registered_years='|'.join(years),archive=p))
  if title and year and au:reviewed.add(i)
write('registry/source_registry.csv',list(S.values()))
write('reports/doi_checks.csv',checks)
print(len(S),len(checks),len(reviewed))
M=merge('literature/matrix_???.csv')
seen={};refs=[];screen=[]
for r in M:
 i=r['source_id'];s=S[i];d=doi(s['doi']);key=d or s['url'] or i
 r['duplicate_of']=seen.get(key,'');seen.setdefault(key,i)
 r['independent_check']=s['metadata_check']
 r['objective']='Study '+s['topics'].replace(';',', ') if s['topics'] else r['title']
 r['assumptions_to_check']={'ORS-001':'Fixed refuel time','ORS-002':'Linear full recharge','ORS-007':'Piecewise charging by technology','TCO-010':'Delhi duty cycle and opportunity cost','IND-072':'Quota selection at pickup hubs','SIM-014':'Poisson arrivals and exponential service','SIM-015':'Closed battery inventory'}.get(i,'See methodology and limitations. No separate extraction.')
 if i=='CHG-068':
  r.update(authors=S['ORS-007']['authors_or_org'],venue=S['ORS-007']['venue'])
 if i=='IND-072':r['quantitative_findings']=r['quantitative_findings'].replace('9,079 vs ~1,920','9,080 petrol vs 2,029 owned vs 1,826 leased (Table 4)')
 if i in ('CHG-061','DEM-005','IND-083','INT-018','INT-043','SIM-006','TCO-003') and d in works:r['authors']=next(a['registered_authors'] for a in checks if a['source_id']==i)
 if not r['duplicate_of']:
  refs.append(f"[{len(refs)}] {r['authors']}, “{r['title']},” *{r['venue']}*, {r['year']}. "+(f"doi: [{d}](https://doi.org/{d})" if d else f"[Source]({r['url']})")+f" ({i})")
 screen.append(dict(source_id=i,date=date,tool_or_database='Local track matrix + archived Crossref',query='matrix_'+i[:3]+'.csv / '+i,decision='link duplicate' if r['duplicate_of'] else 'retain for review',reason=r['duplicate_of'] or r['simulation_relevance'],access_evidence=s['verification'],metadata=s['metadata_check']))
write('literature/review_matrix.csv',M)
write('literature/record_screening.csv',screen)
P('literature/IEEE_references.md').write_text('# Reviewed works · identifier duplicates linked in matrix\n\n'+'\n\n'.join(refs)+'\n')
print('reviews',len(M),len(refs),collections.Counter(S[i]['source_type'] for i in seen.values()),'metadata matched',len(reviewed&set(seen.values())))
# Screen archived search hits against surviving selections. No inferred historical exclusions.
hits=[];known=set()
for p in sorted(P('data/raw/ORS').glob('search_batch*.txt')):
 for l in p.read_text().splitlines():
  if l.startswith('### QUERY:'):q=l.split(': ',1)[1].split(' |')[0]
  if not l.startswith(' - '):continue
  parts=l.split(' | ');d=doi(parts[3]) if len(parts)>3 else ''
  k=d if d.startswith('10.') else norm(parts[1])
  hits.append(dict(query=q,title=parts[1],identifier=d,retained_id=seen.get(k,''),duplicate=k in known,decision='linked' if k in seen else 'outside retained matrix, original reason unknown'))
  known.add(k)
write('literature/ors_search_hits.csv',hits)
logs=[]
for j,q in enumerate(dict.fromkeys(h['query'] for h in hits),1):
 group=[h for h in hits if h['query']==q];n=sum(bool(h['retained_id']) for h in group)
 logs.append(dict(zip(read('literature/prisma_SIM.csv')[0],[f'ORS-S{j:02}',date,'OpenAlex archived result excerpts',q,'retrospective identifier linkage',len(group),'','',n,'Nonmatches unresolved. Repeated hits included.'])))
write('literature/prisma_ORS.csv',logs)
extra=[dict(zip(logs[0],[f'BLR-R{n:02}',date,'web search',q,'selected corroboration only','','','','1',i+' '+l])) for n,(i,q,a,y,t,l,title,url) in enumerate(rechecks,1)]
for n,(q,reason) in enumerate([
 ('Mahindra Treo Zor 550 kg 80 km site:mahindra.com','MKT-085 launch only'),
 ('site:tvsmotor.com iqube 2.3 kwh 114 km','MKT-086 variant'),
 ('site:autocarindia.com real world range tested TVS iQube  range km eco 3.4','MKT-087 earlier variant'),
 ('India petrol combustion CO2 2272 g/litre Peshin petrol emission factor','CHG-076 consultation factor'),
 ('electric scooter measured charger efficiency "charging efficiency" two-wheeler 90% e-scooter charger India battery plug efficiency','CHG-077 component claim'),
 ('site:cea.nic.in weighted average emission factor 0.710 2024-25','CHG-002 replacement URL'),
 ('"Electric Vehicles and the Gig Economy" Bengaluru 24743 Satyan AIJFR','IND-072 table verification'),
 ('site:mint.com OR site:livemint.com "735" Bengaluru CLSA dark stores','BLR-035'),
 ('site:livemint.com Zomato "Bengaluru" EV 25% food deliveries 2025','BLR-045'),
 ('site:3motorcompany.com Bengaluru Urban 2025 772407 519044 EV','BLR-007 blocked, no corroboration')],1):
 extra.append(dict(zip(logs[0],[reason[:3]+f'-W{n:02}',date,'web search',q,'selected checks only','','','',int(n!=10),reason])))
write('literature/screening_log.csv',merge('literature/prisma_???.csv')+extra)
write('data/secondary/DEM_waiting.csv',[dict(zip(H,[k,e,v,'','',u,'survey_derived',g,'2022',i,n])) for k,e,v,u,g,i,n in [
 ('wait_for_new_order','Active food delivery workers',22.3,'min','India','MKT-018','PDF p.68 §5.3.5 after completion. Tier means appear inconsistent with pooled result.'),
 ('daily_waiting','Food and grocery delivery workers',3.5,'h/day','Bengaluru','BLR-053','A3.6 diaries. Included in working duration, no attribution solely to chargers.'),
 ('daily_breaks','Food and grocery delivery workers',1.1,'h/day','Bengaluru','BLR-053','A3.6 food and snack breaks. Do not add to shift without checking overlap.')]])
# Independent checks apply to central values only. Do not promote adjacent notes.
st=read('data/secondary/CHG_bengaluru_charging_stations.csv')
js=json.load(open('data/secondary/CHG_bengaluru_charging_stations.json'))
assert len(st)==js['count']==len(js['stations'])==56
for a,b in zip(st,js['stations']):
 assert a=={k:str(v) for k,v in b.items()},a
print('swap',collections.Counter(r['battery_swapping'] for r in st))
orders=[int(r['ready_time'])-int(r['placement_time']) for p in P('data/raw/DEM/mdrplib_instances').glob('*/orders.txt') for r in csv.DictReader(open(p),delimiter='\t')]
assert len(orders)==15701
bench=dict(zip(['mean','sd','median','p90'],[round(statistics.mean(orders),2),round(statistics.stdev(orders),2),statistics.median(orders),statistics.quantiles(orders,n=10)[-1]]))
subprocess.run([sys.executable,'-I','scripts/collection/blr_verify.py'],check=True)
tom=json.loads(next(P('data/raw/BLR').glob('tom*/*decoded*')).read_text())['CityBentoBox']
rows=[]
for p in sorted(P('data/secondary').glob('*.csv')):
 if 'bengaluru_charging_stations' in p.name:continue
 for j,r in enumerate(read(p),1):
  assert list(r)==H, (p,j)
  i=r['source_id'];s=S[i];k=r['parameter'];v=r['value'];e=r['vehicle_or_entity']
  locator='';u=s['url'];status='pending claim check' if u else 'hold - missing URL'
  if i in ('BLR-041','BLR-042','BLR-044','BLR-048'):r['geography']=s['geography']
  if i=='TCO-029' and v=='111.68':locator='Mint city price table, Bengaluru petrol column'
  if i=='CHG-041' and v in ('767','43.4','38.3','60.9','37.5','35.7','54.2','37','69'):locator='ICCT p.3 Table 1 or footnote 9, reported only'
  if i=='MKT-018' and v in ('94.9','118','59','12.1','22.3'):locator='NCAER PDF p.68 Figs 5.1–2 and §§5.3.4–5'
  if i=='MKT-063' and v in ('8.34','130','115'):locator='Piaggio rated spec and FAQ, conflicting claims'
  if i=='MKT-025' and v in ('32','24'):locator='Swiggy 2025 dinner and mileage passages, approximate or disputed'
  if i in locations and (i!='BLR-016' or v=='4784'):locator=locations[i]
  if i=='BLR-016' and v!='4784':status='hold - original press note missing'
  if i=='BLR-001' and 'hourly' in p.name:locator='TomTom weekHour, recomputed BLR review'
  if i=='BLR-001' and 'traffic' in p.name:
   a=tom[{'2024':'previousData','2025':'currentData'}[r['year']]]['metro' if 'metro' in e else 'center']['all']
   if '_monthly_' in k:
    month=list(calendar.month_abbr).index(k[-3:].title())
    entry=next(z for z in a['monthly'] if int(z['time'][5:7])==month)
    assert entry['v' if k.startswith('avg_speed') else 'c']==float(v)
    locator='TomTom monthly '+r['year']+' '+str(month)
   if k.endswith('_annual'):
    assert a['base'][dict(avg_speed_annual='v',congestion_level_annual='c',freeflow_speed_annual='fv')[k]]==float(v)
    locator='TomTom annual base '+r['year']
   if k.startswith('avg_speed_') and 'rush' in k:
    assert a['am' if 'morning' in k else 'pm' if 'evening' in k else 'ampm']['v']==float(v)
    locator='TomTom rush summary '+r['year']
  if i=='BLR-029':locator='IMD 1991–2020 normal, annual or month row'
  if i=='BLR-004':locator='31 Dec 2025 transport register, see blr_verify.py'
  if i=='BLR-006' and v in ('100150','91693'):locator='Lok Sabha starred Q68, partial 2025'
  if i=='BLR-064':status='hold - tertiary source misclassified';r['notes']+=' Excluded. Original official label unsupported.'
  if i=='BLR-050':r['high']='';r['notes']+=' Planned 20 excluded as upper bound.'
  if i=='CHG-077':locator='Zest p.3 efficiency lower bound'
  if i=='MKT-087':locator='Autocar India indexed road test summary'
  if i=='TCO-009' and k=='tco_per_km' and v in ('1.48','2.46','1.28','2.35','2.69','3.21'):locator='CEEW national cost hierarchy in summary'
  if i in ('BLR-014','IND-072') and v in ('98.9','9.2','38','2.6','7415','17446','24743','21966','1665','5066','3069','11.7','72.9','69.7'):
   locator='AIJFR Tables 3–4 and charging, finance and coverage discussion'
   u='https://www.aijfr.com/papers/2026/5/8083.pdf#page=1'
  if i=='BLR-035' or i=='MKT-037' and v=='735':locator='Mint Bengaluru five platforms';u=S['BLR-035']['url']
  if i=='BLR-045' and v=='25' and k.startswith('ev_share'):locator='Mint over 25%, strict lower bound'
  if i=='MKT-024' and k=='qc_gmv':locator='Bain quick commerce, CY2025'
  if i=='MKT-053' and e=='TVS iQube 2.3 kWh' and k in ('battery_capacity','range_idc'):locator='TVS variant page indexed specification';u=S['MKT-086']['url']
  if i=='MKT-085':locator='Launch release, opening section'
  if i=='IND-001' and v=='10000':locator='Amazon announcement, lower bound'
  if i=='IND-055' and v=='50':locator='YouGov India paragraph'
  if i=='CHG-076':locator='India GHG PDF p.25'
  if i=='CHG-002' and v=='0.71':locator='Weighted average including RES, FY25';u='https://cea.nic.in/api/cdm-report-version/view-pdf/hi/78#page=27'
  if i=='CHG-049' and v=='56':locator='CSV/JSON map object count'
  if i in ('TCO-027','CHG-004') and v in ('4.5','4.50','70','200'):locator='KERC Annex 9 LT-6(c)/HT'
  if i=='TCO-010' and k=='tco_per_km' and 'last-mile' in e:locator='ICCT Fig. 4'
  if i=='INT-016' and v in ('65.4','99.3'):locator='Fig. 4 discussion'
  if i=='DEM-006' and k=='food_prep_time_mean' and v in ('8.45','9.34'):locator='Table II p.8, units inferred';u='https://arxiv.org/pdf/2008.12905'
  if i=='DEM-002' and k.removeprefix('food_prep_time_') in bench and k.startswith('food_prep_time_'):
   assert float(v)==bench[k.removeprefix('food_prep_time_')]
   locator='MDRP ready minus placement, 10 base instances'
  if i.startswith('POL-'):locator=r['notes']
  if locator:status='selected value checked, see limits'
  unit=r['unit'];factor={'tCO2/MWh':1000,'kg CO2/L':1000,'kWh':1000,'h/day':60,'m/s':3.6}.get(unit,1)
  def scale(a):
   if not a or factor==1:return a
   return format(float(a)*factor,'.10g')
  r.update(record_id=f'{p.stem}-{j:04}',source_file=str(p),url=s['url'],publication_date=s['publication_date'],retrieved=s['accessed_date'],source_confidence=s['reliability'],method_or_evidence=s['verification'],source_limits=s['reliability_notes'],claim_check=status,check_url=u if locator else '',locator=locator,standard_unit={'tCO2/MWh':'g CO2/kWh','kg CO2/L':'g CO2/L','kWh':'Wh','h/day':'min/day','m/s':'km/h'}.get(unit,unit),standard_value=scale(v),standard_low=scale(r['low']),standard_high=scale(r['high']),application=dict(MKT='E1/E4/E6',TCO='E2/E7/E8',CHG='E3/E4/E5/E7/E8',BLR='E6/E9',IND='E1/E6/E10',INT='comparison only',DEM='E6',SIM='E3/E4/E8',POL='E1/E2/E10')[i[:3]])
  r['original_value_type']=r['value_type']

  r['evidence_class']=s['source_type'] if s['source_type'] in ('news','company_disclosure') else r['value_type']
  if i=='BLR-064':r['evidence_class']='tertiary source, exclude'
  if i=='BLR-007':r['evidence_class']='unverified third-party compilation'
  if i in ('MKT-071','SIM-019'):r['evidence_class']='cycle study, not measured delivery use'
  if i=='MKT-025' and v=='1.24':r['evidence_class']='untraced press interpretation, exclude'
  if i=='CHG-049':r['evidence_class']='crowdsourced map count'
  if i=='IND-001':r['evidence_class']='company disclosure'
  if i=='BLR-011':r['standard_value']=str(round(float(v)*3.6,2))
  if i=='BLR-040':r['evidence_class']='estimate cited by government'
  if i=='IND-055':r['evidence_class']='survey_derived'
  rows.append(r)
write('docs/simulation_parameter_inventory.csv',rows)
print(len(rows),collections.Counter(r['claim_check'] for r in rows))
print('missing url',sum(not r['url'] for r in S.values()),'duplicate',sum(bool(r['same_identifier_as']) for r in S.values()))
print('non-numeric',set(r[k] for r in rows for k in ('value','low','high') if r[k] and not re.fullmatch(r'-?\d*\.?\d+(?:e[+-]?\d+)?',r[k])))
for r in read('docs/initial_inventory.csv'):
 assert hashlib.sha256(P(r['file']).read_bytes()).hexdigest()==r['sha256'],r['file']
gaps=read('docs/parameter_gaps.csv')
for table,key in [(rows,'record_id'),(M,'source_id'),(gaps,'gap_id'),(read('literature/screening_log.csv'),'search_id')]:
 counts=collections.Counter(r[key] for r in table)
 assert max(counts.values())==1,[i for i in counts if counts[i]>1]
assert all(r['evidence_anchor'] in S for r in gaps)
assert all(r['source_id'] in S for r in rows+M)
assert all(r['unit'] and r['value_type'] for r in rows)
for r in rows:
 if r['low'] and r['high'] and float(r['low'])>float(r['high']):print('reversed bounds',r['record_id'])
print('Screening entries',len(read('literature/screening_log.csv')))
print('DOIs',len({doi(r['doi']) for r in checks}),len({doi(r['doi']) for r in checks if r['source_id'] in reviewed}))
print('missing metadata',[(i,r['doi']) for i,r in S.items() if r['doi'] and r['metadata_check']=='no archived match'])
print('URL checks',collections.Counter(links.values()))
