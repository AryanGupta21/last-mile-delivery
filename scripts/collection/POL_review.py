"""Rebuild the 2026-12-15 clause review from hand-coded archived PDF extracts."""
import csv, pathlib
root=pathlib.Path(__file__).resolve().parents[2]
with (root/'registry/sources_POL.csv').open() as f:
    sources={int(r["source_id"][4:]):r for r in csv.DictReader(f)}
def export(path,template,rows):
    with (root/template).open() as f: header=next(csv.reader(f))
    assert all(len(r)==len(header) for r in rows)
    with (root/path).open('w',newline='') as f:
        out=csv.writer(f);out.writerow(header);out.writerows(rows)
rows=[]
def extract(n,entity,period,where,*items):
    for name,v,u in items:
        bounds=isinstance(v,tuple)
        rows.append([name,entity,'' if bounds else v, v[0] if bounds else '',v[1] if bounds else '',u,'official_statistic',sources[n]['geography'],period,sources[n]['source_id'],where])
extract(1,'PM E-DRIVE registered e-2W','FY2024-25','S.O. 4424(E) p.3 §3 historical schedule. Subject to ex-factory cap.',('incentive_rate',5000,'INR/kWh'),('vehicle_cap',10000,'INR/vehicle'))
extract(1,'PM E-DRIVE registered e-2W','2025-04-01 to 2028-03-31','S.O. 4424(E) p.3 §§3,5. Conditional on funds, eligibility and claim submission by 2027-12-31. Take lowest applicable cap. INR 1.5 lakh = 150000.',('incentive_rate',2500,'INR/kWh'),('vehicle_cap',5000,'INR/vehicle'),('price_cap_share',15,'% ex-factory'),('eligible_ex_factory_ceiling',150000,'INR/vehicle'))
extract(1,'PM E-DRIVE all segments','2026-08-10','S.O. 4424(E) p.3 §2 incl. EMPS. Allocation, not expenditure.',('scheme_outlay',11900,'INR crore'))
extract(3,'PM E-DRIVE all segments','2026-07-22','RS 2330 p.1 pre-amendment. Allocation, not expenditure.',('scheme_outlay',10900,'INR crore'))
extract(3,'FAME II','2019-04-01 to 2024-03-31','RS 2330 p.1 as reported July 2026',('scheme_outlay',11500,'INR crore'))
extract(3,'FAME II oil company installations','2026-07-01','RS 2330 Annex I Table 4. Karnataka only, three OMCs. No connector availability.',('installed_public_charging_stations',785,'stations'))
rows[-1][7]='Karnataka'
extract(3,'PM E-DRIVE charger proposals','2026-07-24','RS 2330 Annex II Table 4. Karnataka approved only, do not add to installed.',('approved_chargers',1571,'chargers'))
rows[-1][7]='Karnataka'
extract(8,'FAME II excluding buses','2026','CAG Report 10 Table 9, historical approvals, recoveries initiated. Year of report.',('ineligible_vehicle_approvals',952,'vehicles'),('ineligible_approved_incentive',6.78,'INR crore'))
extract(21,'Delivery and e-commerce 2W/3W','2030','§4.1.2 before §4.1.3. Aspirational clean mobility, no compliance constraint.',('clean_mobility_goal',100,'% fleet'))
extract(21,'2W/3W battery swap station','2025-30','§4.3.2.3 p.19 all zones. Ceiling, no evidence of disbursement or operating stock.',('capital_subsidy',25,'%'),('capital_subsidy_cap',300000,'INR/station'),('programme_station_limit',500,'stations'))
extract(25,'Platform or aggregator','2025','Act 72 §20 and Schedule. Statutory bounds per transaction. Check category notification and cap.',('gig_welfare_fee_band',(1,5),'% worker payout'))
extract(29,'Charging and swapping stations','FY2025-26 to FY2027-28','Annex 9 LT-6(c)/HT. 450 paise = INR 4.50. LT sanctioned load or HT billing demand. Excludes other charges.',('energy_rate',450,'paise/kWh'),('lt_fixed',70,'INR/kW/month'),('ht_demand',200,'INR/kVA/month'))
extract(36,'Covered Delhi providers','2023','§3(1) associated/integrated motor vehicles, buses excluded.',('scope_threshold',25,'vehicles'))
for month,a,b in [(6,10,5),(12,25,15),(24,50,25),(36,75,50),(48,100,75),(60,100,100)]:
    for entity,x in [('2W/3W goods',a),('4W goods',b)]:
        extract(36,'Delivery service provider '+entity,'2023',f'Gazette p.25 within {month} months after notification. New fleet only. Overlay POL-040 §8.5.',(f'new_fleet_ev_share_month_{month}',x,'%'))
extract(36,'Delivery service provider','2030-04-01','Gazette p.25 para (6). Entire fleet.',('required_ev_share',100,'% fleet'))
extract(40,'NCT Delhi new 2W registrations','2028-04-01','§8.2.1 registration rule distinct from onboarding. Check for amendments.',('ev_registration_share',100,'%'))
extract(58,'FAME II e-2W','2021-06 to 2023-05','ICCT executive summary two-wheeler segment. Historical schedule reported by ICCT, not a current entitlement.',('incentive_rate',15000,'INR/kWh'),('price_cap_share',40,'% ex-showroom'))
export('data/secondary/POL_policy_parameters.csv','data/secondary/DEM_distribution_parameters.csv',rows)
reviews=[]
def review(n,vehicles,method,data,result,limit,gap,uses):
    s=sources[n]
    reviews.append([s['source_id'],'Sumati Kohli' if n==58 else s['authors_or_org'],s['title'],s['venue'],s['publication_date'][:4],s['doi'],s['url'],'TCO_model' if n==58 else 'policy_analysis',s['geography'],vehicles,method,data,result,limit,gap,uses,'yes'])
review(1,'e-2W; L5','Trace changes by category','S.O. 4424(E) §§2–5','INR 2500/kWh up to INR 5000 and 15% ex-factory from April 2025 for eligible 2W','Fund limited','Invoice-level eligibility','TCO_breakeven')
review(3,'EV','Compare scheme outputs','RS 2330 annexes I and II','785 Karnataka oil company stations installed under FAME II','Subset, no availability','Platform compatibility','charging_queueing')
review(8,'EV','Check audit exceptions','CAG Table 9','952 ineligible approvals, INR 6.78 crore','Recovery changes net expense','Purchase subsidy incidence','TCO_breakeven')
review(21,'2W; 3W','Separate goals from incentives','GO §§4.1.2 and 4.3.2.3','500 possible swap sites at up to INR 300000 each','No utilisation count','Commissioned stations','swap_vs_plugin; fleet_penetration')
review(25,'delivery platforms','Identify liable entity','Act 72 §20','1–5% of payout statutory range','Notification-dependent','Net earnings incidence','TCO_breakeven')
review(29,'station customers','Separate fixed and marginal charges','KERC Annex 9 LT-6(c)/HT','450 paise/kWh before extras','Not retail price','Actual bill and utilisation','swap_vs_plugin')
review(36,'goods 2W; 3W; 4W','Identify denominator and deadline','Delhi Gazette pp.24–25','75% new 2W/3W by year three','Delhi only','Compliance observed','fleet_penetration')
review(40,'2W; light goods','Check overlay on 2023 scheme','Clauses 8.2, 8.5 and 13','Only EV new 2W registration from April 2028','Separate onboarding restrictions','Implementation and exemptions','mixed_fleet')
review(58,'2W; passenger 3W','Compare upfront and lifetime costs','ICCT executive summary representative models','Peak 2W incentive INR 15000/kWh capped at 40%','Passenger 3W differs from freight','Loaded urban cargo cost','TCO_breakeven')
export('literature/matrix_POL.csv','literature/matrix_DEM.csv',reviews)
export('literature/prisma_POL.csv','literature/prisma_DEM.csv',[
['POL-S01','2026-12-15','Local PDF text review','POL raw prefixes 001 003 008 021 024 026 030 032 043','Purposive India, Karnataka and Delhi policy comparison',9,9,9,9,'0 within selected set. Full text accessed, relevant clauses assessed. No historical search counts reconstructed.'],
['POL-S02','2026-12-15','Web search, selected result','site:pmedrive.heavyindustries.gov.in PM E DRIVE 4424 August 2026 amendments two wheeler','Portal POL-004 corroboration only','',1,0,0,'1 duplicate scheme summary, POL-001 controls'],
['POL-S03','2026-12-15','Web search, selected results','Karnataka Act 29 2026 electric two wheelers three wheelers road tax exemption 2026 electric motorcycles','Tax status','','2',0,0,'1 consolidated law extract insufficient for class-specific advice, 1 duplicate policy copy']])
