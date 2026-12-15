"""Write hand-transcribed BLR parameter rows (values copied from the cited sources) to
data/secondary/BLR_*.csv. Open-Meteo rows are appended from a generated file.
Usage: python3 -I blr_write_secondary_manual.py <secondary_dir> <openmeteo_rows_csv>"""
import sys, csv, os
HDR = ["parameter","vehicle_or_entity","value","low","high","unit","value_type","geography","year","source_id","notes"]
D, OM = sys.argv[1], sys.argv[2]
B = "Bengaluru"
def R(p, e, v, u, vt, y, s, n, lo="", hi="", g=B): return [p, e, v, lo, hi, u, vt, g, y, s, n]

TT = "TomTom probe GPS data (navigation devices/apps, mostly cars); 'city' = central city area, 'metro' = wider metro area. Values decoded from page's embedded data and cross-checked against displayed text."
speeds = [
 R("congestion_level_annual","Bengaluru, TomTom city area",74.4,"% extra travel time vs free flow","experimentally_measured",2025,"BLR-001",TT+" 2nd most congested of ~492 cities (BLR-002)."),
 R("congestion_level_annual","Bengaluru, TomTom city area",72.7,"% extra travel time vs free flow","experimentally_measured",2024,"BLR-001",TT+" previousData series."),
 R("congestion_level_annual","Bengaluru, TomTom metro area",60.0,"% extra travel time vs free flow","experimentally_measured",2025,"BLR-001",TT),
 R("congestion_level_annual","Bengaluru, TomTom metro area",58.8,"% extra travel time vs free flow","experimentally_measured",2024,"BLR-001",TT),
 R("avg_speed_annual","Bengaluru, TomTom city area",16.6,"km/h","experimentally_measured",2025,"BLR-001",TT+" All hours, all days."),
 R("avg_speed_annual","Bengaluru, TomTom city area",17.6,"km/h","experimentally_measured",2024,"BLR-001",TT),
 R("avg_speed_annual","Bengaluru, TomTom metro area",18.9,"km/h","experimentally_measured",2025,"BLR-001",TT),
 R("avg_speed_annual","Bengaluru, TomTom metro area",19.7,"km/h","experimentally_measured",2024,"BLR-001",TT),
 R("freeflow_speed_annual","Bengaluru, TomTom city area",29.1,"km/h","experimentally_measured",2025,"BLR-001",TT+" Free-flow travel time stated as 2 min 4 s per km (BLR-002) = ~29 km/h."),
 R("freeflow_speed_annual","Bengaluru, TomTom city area",30.4,"km/h","experimentally_measured",2024,"BLR-001",TT),
 R("freeflow_speed_annual","Bengaluru, TomTom metro area",30.3,"km/h","experimentally_measured",2025,"BLR-001",TT),
 R("travel_time_per_10km","Bengaluru, TomTom city area",36.15,"min/10 km","experimentally_measured",2025,"BLR-001",TT+" Displayed as 36 min 9 s; 3 min 37 s per km (BLR-002)."),
 R("travel_time_per_10km","Bengaluru, TomTom city area",34.17,"min/10 km","experimentally_measured",2024,"BLR-060","34 min 10 s reported by Indian Express quoting TomTom; consistent with 17.6 km/h."),
 R("travel_time_per_10km_morning_rush","Bengaluru, TomTom city area",41.1,"min/10 km","experimentally_measured",2025,"BLR-001",TT+" 41 min 6 s; morning rush hour = 10:00 for city area."),
 R("travel_time_per_10km_evening_rush","Bengaluru, TomTom city area",45.45,"min/10 km","experimentally_measured",2025,"BLR-001",TT+" 45 min 27 s; evening rush hour = 18:00."),
 R("avg_speed_morning_rush","Bengaluru, TomTom city area",14.6,"km/h","experimentally_measured",2025,"BLR-001",TT+" Peak hour 10:00; congestion 94.2%."),
 R("avg_speed_evening_rush","Bengaluru, TomTom city area",13.2,"km/h","experimentally_measured",2025,"BLR-001",TT+" Peak hour 18:00; congestion 115.2%."),
 R("avg_speed_rush_hours_combined","Bengaluru, TomTom city area",13.9,"km/h","experimentally_measured",2025,"BLR-001",TT+" 1 km/h slower than 2024; congestion 103.9%."),
 R("avg_speed_morning_rush","Bengaluru, TomTom city area",15.3,"km/h","experimentally_measured",2024,"BLR-001",TT),
 R("avg_speed_evening_rush","Bengaluru, TomTom city area",14.2,"km/h","experimentally_measured",2024,"BLR-001",TT),
 R("avg_speed_morning_rush","Bengaluru, TomTom metro area",16.7,"km/h","experimentally_measured",2025,"BLR-001",TT+" Peak hour 09:00; congestion 76.8%."),
 R("avg_speed_evening_rush","Bengaluru, TomTom metro area",14.9,"km/h","experimentally_measured",2025,"BLR-001",TT+" Peak hour 18:00; congestion 96.0%."),
 R("avg_speed_highways","Bengaluru, TomTom metro area highways",51.1,"km/h","experimentally_measured",2025,"BLR-001",TT+" Free flow 62.6 km/h; evening peak 46.2 km/h. City area has no highways."),
 R("avg_speed_non_highways","Bengaluru, TomTom metro area non-highway roads",18.7,"km/h","experimentally_measured",2025,"BLR-001",TT+" AM peak 16.5, PM peak 14.7 km/h."),
 R("distance_driven_in_15min","Bengaluru, TomTom city area",4.2,"km","experimentally_measured",2025,"BLR-001",TT+" 2.5 km at 18:00."),
 R("rush_hour_time_lost_per_driver","Bengaluru, TomTom city area",168,"h/year","modelled_estimate",2025,"BLR-001","TomTom estimate for a regular rush-hour commuter; +12 h 46 min vs 2024."),
 R("worst_day_congestion","Bengaluru, TomTom city area",101.4,"% extra travel time vs free flow","experimentally_measured",2025,"BLR-001","Worst day 2025-05-17 (Saturday); 14.4 km/h."),
 R("worst_day_congestion","Bengaluru, TomTom metro area",87.8,"% extra travel time vs free flow","experimentally_measured",2025,"BLR-001","Worst day 2025-08-13; 15.9 km/h."),
]
mon = ["jan","feb","mar","apr","may","jun","jul","aug","sep","oct","nov","dec"]
c25=[71,68.6,68.6,71.9,76.9,77,78.8,77.3,80.7,72.4,74.3,73.6]; v25=[16.9,17.2,17.3,17,16.5,16.4,16.2,16.4,16,16.8,16.6,16.6]
c24=[68,68.1,64.3,61.2,66.8,74.1,79,79.1,75.9,77.7,75.2,81.3]; v24=[18,18,18.5,19.1,18.3,17.6,17,17,17.2,17.1,17.4,16.7]
for i,m in enumerate(mon):
    speeds.append(R(f"congestion_level_monthly_{m}","Bengaluru, TomTom city area",c25[i],"% extra travel time vs free flow","experimentally_measured",2025,"BLR-001",TT+" Monthly mean; monsoon months (May-Sep) highest."))
    speeds.append(R(f"avg_speed_monthly_{m}","Bengaluru, TomTom city area",v25[i],"km/h","experimentally_measured",2025,"BLR-001",TT+" Monthly mean, all hours."))
    speeds.append(R(f"congestion_level_monthly_{m}","Bengaluru, TomTom city area",c24[i],"% extra travel time vs free flow","experimentally_measured",2024,"BLR-001",TT+" Monthly mean."))
    speeds.append(R(f"avg_speed_monthly_{m}","Bengaluru, TomTom city area",v24[i],"km/h","experimentally_measured",2024,"BLR-001",TT+" Monthly mean, all hours."))
speeds += [
 R("congestion_level_annual","Bengaluru, TomTom city area",71,"% extra travel time vs free flow","news_reported",2019,"BLR-059","TomTom 2019 index as reported by Knight Frank (ranked #1 worldwide in 2019). Methodology changed since; not directly comparable with 2025."),
 R("tomtom_world_rank_congestion","Bengaluru, TomTom city area",3,"rank","news_reported",2024,"BLR-068","TOI: 6th in 2023, 3rd in 2024, 2nd in 2025 (by congestion level)."),
 R("tomtom_world_rank_congestion","Bengaluru, TomTom city area",2,"rank","experimentally_measured",2025,"BLR-002","Behind Mexico City (75.9%)."),
 R("peak_journey_speed_major_corridors_private","Bengaluru major corridors, private vehicles",11,"km/h","experimentally_measured",2015,"BLR-003","CMP 2020 speed & delay (floating car) survey, peak hour, base year ~2015-2019 surveys; LoS 4. Text: network speeds mostly <20 km/h; core area <11 km/h."),
 R("peak_journey_speed_major_corridors_public_transport","Bengaluru major corridors, buses",8,"km/h","experimentally_measured",2015,"BLR-003","CMP 2020 speed & delay survey for public transport; LoS 4."),
 R("network_speed_BAU_2031","Bengaluru network, all directions",8,"km/h","modelled_estimate",2031,"BLR-003","CMP BAU scenario forecast; <5 km/h in peak direction."),
 R("target_journey_speed_private","Bengaluru major corridors",27,"km/h","assumed_in_source",2031,"BLR-003","CMP target under sustainable scenario (LoS 2)."),
 R("avg_speed_high_density_roads_ASTraM","Bengaluru high-density roads (BTP ASTraM)",19.4,"km/h","news_reported",2025,"BLR-026","Bangalore Mirror citing BTP ASTraM analysis; 2023 = 20.4, 2024 = 19.2 km/h. Peak/off-peak definition not stated."),
 R("avg_speed_high_density_roads_ASTraM","Bengaluru high-density roads (BTP ASTraM)",19.2,"km/h","news_reported",2024,"BLR-026","See 2025 row."),
 R("avg_speed_high_density_roads_ASTraM","Bengaluru high-density roads (BTP ASTraM)",20.4,"km/h","news_reported",2023,"BLR-026","See 2025 row."),
 R("avg_speed_ATCS_corridors_after","Bengaluru adaptive-signal (BATCS) corridors",15,"km/h","news_reported",2024,"BLR-027","BTP data: 12.5 -> 15 km/h after AI signals (72 junctions, May 2024); 3.5 km stretch 17 -> 14 min.",lo=12.5),
 R("avg_speed_JC_Road","JC Road corridor",7.82,"km/h","news_reported",2024,"BLR-027","After BATCS; before 4.87 km/h (+61%).",lo=4.87),
 R("peak_speed_ORR","Outer Ring Road tech corridor",4.4,"km/h","news_reported",2023,"BLR-028","ORRCA (company association) report via Hindustan Times; method not published; queues up to 3 km. Low reliability (industry lobby)."),
 R("spot_speed_mean_arterial","Bengaluru arterial roads (spot speeds)",48,"km/h","experimentally_measured",2022,"BLR-017","BIGRS/JHU roadside speed observations Nov 2021-Oct 2022, 25 sites, 172,164 obs, 07:30-19:00 + night; free-moving spot speeds, NOT journey speeds. 25% speeding."),
 R("spot_speed_mean_collector_local","Bengaluru collector/local roads (spot speeds)",45,"km/h","experimentally_measured",2022,"BLR-017","As above; 27% above limit; 92% above 30 km/h."),
 R("spot_speed_mean_expressway","Bengaluru expressways (spot speeds)",62,"km/h","experimentally_measured",2022,"BLR-017","As above; 37% above limit."),
 R("speed_limit_range","Bengaluru Metropolitan Region roads",None,"km/h","official_statistic",2022,"BLR-017","Posted limits range 40-80 km/h by road and vehicle class.",lo=40,hi=80),
 R("speed_index_city_effect","Bangalore (vs mean of 180 Indian cities)",-0.24,"log points","modelled_estimate","2016-2017","BLR-009","Akbar et al. 2023 AER Table 3: 7th slowest of 180 cities; mean city speed across sample 24.1 km/h (Google Maps simulated trips)."),
 R("congestion_factor_city_effect","Bangalore (vs mean of 180 Indian cities)",0.18,"log points","modelled_estimate","2016-2017","BLR-009","Highest congestion factor of 180 cities (Mumbai 0.16, Delhi 0.15): ~18% slower relative to own free-flow than average city."),
 R("mean_city_speed_180_cities","180 Indian cities (benchmark)",24.1,"km/h","modelled_estimate","2016-2017","BLR-009","Naive mean of city mean speeds; sd 3.8; p1 14.9, p99 34.0. Peak (18:30-19:00) ~25% slower than night across all cities; >35% in largest cities.",lo=14.9,hi=34.0,g="India"),
 R("mean_speed_two_wheeler_midblock","Two-wheelers, undivided urban mid-block, Bangalore",12.7,"m/s","experimentally_measured","~2017","BLR-011","Kotagi et al. 2020 JTTE video study; = 45.7 km/h; uncongested mid-block, not network speed. Cars 12.6 m/s, heavy vehicles 11.2 m/s."),
 R("mean_speed_car_midblock","Cars, undivided urban mid-block, Bangalore",12.6,"m/s","experimentally_measured","~2017","BLR-011","As above (= 45.4 km/h)."),
 R("bus_priority_lane_travel_time_improvement_worst10pct","BMTC buses on Silk Board-KR Puram BPL",None,"%","experimentally_measured","2020-2021","BLR-010","Karthik et al. 2023: improvement in worst-10% travel times after BPL, GPS data; peaks 07-11 and 17-21 IST.",lo=4,hi=28),
 R("mtw_filtering_sideswipe_risk_ratio","Powered two-wheelers filtering vs non-filtering",3,"ratio","experimentally_measured","~2022","BLR-012","Samalla & Chunchu 2024 (Indian city trajectory data; city not confirmed in abstract): side-swipe crash risk while filtering about 3x the risk when not filtering.",g="India"),
 R("mtw_risky_interactions_share","Motorised two-wheelers following/filtering",8.2,"% of interactions (TTC-based)","experimentally_measured","~2021","BLR-013","Damani & Vedagiri 2023 IATSS Research, two Indian cities (abstract only).",g="India"),
 R("avg_speed_at_monitored_locations_post_campaign","Bengaluru (speed-enforcement campaign sites)",36.56,"km/h","news_reported",2026,"BLR-061","The Hindu: average speed fell 45.91 -> 36.56 km/h after media+enforcement campaign; spot speeds at monitored locations, not network travel speed.",hi=45.91),
]
city = [
 R("municipal_area","Greater Bengaluru Authority (5 city corporations)",712,"km2","news_reported",2025,"BLR-019","Deccan Herald: GBA jurisdiction unchanged from BBMP at 712 sq km. Conflicts: The Hindu 720.9 sq km (BLR-020); Census 2011 BBMP 710 km2 (BLR-022)."),
 R("municipal_area","Greater Bengaluru Authority (5 city corporations)",720.9,"km2","news_reported",2025,"BLR-020","The Hindu on BBMP dissolution (2 Sep 2025)."),
 R("ward_count","Greater Bengaluru Authority",369,"wards","official_statistic",2025,"BLR-019","Final delimitation notified 19 Nov 2025: Central 63, North 72, South 72, West 112, East 50. BBMP had 198 wards."),
 R("corporation_area_central","Bengaluru Central City Corporation",78,"km2","news_reported",2025,"BLR-019","Areas per DH categorisation as compiled; sum = 712."),
 R("corporation_area_north","Bengaluru North City Corporation",158,"km2","news_reported",2025,"BLR-019",""),
 R("corporation_area_south","Bengaluru South City Corporation (Koramangala, HSR, BTM, JP Nagar)",147,"km2","news_reported",2025,"BLR-019",""),
 R("corporation_area_east","Bengaluru East City Corporation (Whitefield, KR Puram, Marathahalli)",168,"km2","news_reported",2025,"BLR-019",""),
 R("corporation_area_west","Bengaluru West City Corporation",161,"km2","news_reported",2025,"BLR-019",""),
 R("population_city","BBMP (municipal corporation)",8443675,"persons","official_statistic",2011,"BLR-022","Census 2011; UA 8,520,435; Bengaluru Urban district 9,621,551."),
 R("population_density_city","BBMP",11893,"persons/km2","official_statistic",2011,"BLR-022","Census 2011 A-4 (area 710 km2)."),
 R("population_city_agglomeration","Bengaluru (UN Degree-of-Urbanisation city)",13187000,"persons","modelled_estimate",2025,"BLR-021","UN WUP 2025: 13.187 million (rank 24 globally); 2000 = 6.052 M; 2050 = 14.258 M. Different spatial definition than BBMP."),
 R("registered_vehicles_total","Bengaluru (RTOs in city)",12378317,"vehicles","official_statistic",2025,"BLR-004","Transport Dept statement as on 31-12-2025 (cumulative register; not de-registered for scrapped vehicles)."),
 R("registered_two_wheelers","Bengaluru (RTOs in city)",8460747,"vehicles","official_statistic",2025,"BLR-004","Non-transport 2W as on 31-12-2025 = 68.4% of total register."),
 R("registered_cars","Bengaluru (RTOs in city)",2436094,"vehicles","official_statistic",2025,"BLR-004","Non-transport cars as on 31-12-2025."),
 R("registered_goods_3W","Bengaluru light goods three-wheelers",80108,"vehicles","official_statistic",2025,"BLR-004","Light goods vehicle 3W as on 31-12-2025; LGV 4W = 238,640."),
 R("registered_autorickshaws","Bengaluru passenger 3W (A/R)",371269,"vehicles","official_statistic",2025,"BLR-004","As on 31-12-2025."),
 R("two_wheeler_share_of_register","Bengaluru vehicle register",68.4,"%","official_statistic",2025,"BLR-004","Computed: 8,460,747 / 12,378,317."),
 R("registered_vehicles_total","Bengaluru (RTOs in city)",12168223,"vehicles","official_statistic",2024,"BLR-005","As on 31-12-2024; 2W 8,166,697 (67.1%)."),
 R("new_registrations_dec","Bengaluru (RTOs in city)",53398,"vehicles/month","official_statistic",2025,"BLR-004","December 2025; of which 2W 32,874."),
 R("new_registrations_annual","Bengaluru Urban district (Vahan)",772407,"vehicles/year","official_statistic",2025,"BLR-007","Third-party compilation of Vahan dashboard (3MotorCompany); 2W 519,044 (67.2%); EV 106,912 (13.8%). Not independently verified on Vahan."),
 R("ev_share_new_registrations","Bengaluru Urban district (Vahan)",13.8,"%","official_statistic",2025,"BLR-007","As above; e-2W 16.7% of new 2W; e-3W 11% of new 3W; 2026 to 4 Nov: 17.4%."),
 R("ev_registrations_annual","Bengaluru district",100150,"vehicles/year","official_statistic",2024,"BLR-006","MoRTH reply, Lok Sabha Starred Q68 (4 Dec 2025), from Vahan: 2020 7,354; 2021 19,631; 2022 58,450; 2023 91,128; 2024 100,150; 2025 (to 27 Nov) 91,693. Karnataka 2024 = 177,646."),
 R("ev_registrations_annual","Bengaluru district",91693,"vehicles/year","official_statistic",2025,"BLR-006","Partial year to 27-11-2025."),
 R("new_registrations_annual_fy","Bengaluru",722000,"vehicles/year","news_reported","2024-25","BLR-008","Deccan Herald from Transport Dept: 4.68 lakh 2W, 1.45 lakh cars in FY2024-25; ~2,000/day."),
 R("vehicles_added_per_day","Bengaluru",1500,"vehicles/day","news_reported",2025,"BLR-062","HT citing Transport Dept; DH gives ~2,000/day for FY25 (BLR-008)."),
 R("road_network_length","Bengaluru (BBMP roads)",12878.84,"km","news_reported",2025,"BLR-023","BBMP figure via Bangalore Mirror (Feb 2025)."),
 R("arterial_subarterial_length","Bengaluru (BBMP)",1344.84,"km","news_reported",2025,"BLR-023","Arterial + sub-arterial; planned upgrade of 337 km ward roads -> 1,682.10 km major roads."),
 R("road_network_length","Bengaluru",14000,"km","assumed_in_source",2024,"BLR-024","B-SMILE elevated corridor DPR (2025) states ~14,000 km and road density 8.2 km/km2; source of figure not given."),
 R("road_network_length","Bengaluru",15000,"km","news_reported","2024-25","BLR-008","Deccan Herald; used to compute 823 vehicles/km road."),
 R("road_network_length","Bengaluru",13000,"km","news_reported",2026,"BLR-025","The Hindu citing State Finance Commission report: ~13,000 km, stagnant for >10 years; 1,074 km new roads needed in 4 years."),
 R("road_density","Bengaluru",8.2,"km/km2","assumed_in_source",2024,"BLR-024","B-SMILE DPR."),
 R("vehicles_per_km_road","Bengaluru",823,"vehicles/km","news_reported","2024-25","BLR-008","DH: up from 761 in 2023-24; denominator 15,000 km."),
 R("mode_share_two_wheeler_peak_hour_motorised","Bengaluru residents, peak-hour motorised trips",23.5,"%","survey_derived",2015,"BLR-003","CMP 2020 household survey base year 2015: car/taxi 21.0%, 2W 23.5%, auto 7.7%, PT 47.8% of 1,259,633 peak-hour trips."),
 R("avg_trip_length_two_wheeler","Bengaluru 2W trips",9.8,"km","survey_derived",2015,"BLR-003","CMP 2020: car 10.2, taxi 13.1, bus ~12, walk 1.0 km; BAU 2031 2W 16.8 km."),
 R("two_wheeler_share_midblock_traffic","Bengaluru screenline traffic composition",52,"% of vehicles","survey_derived",2016,"BLR-063","ATO 'Bengaluru state of play' citing CTTP surveys: 2W 52%, car 25%, auto 19% at typical midblock/screenline locations."),
 R("elevation_city_reference","Bengaluru",920,"m above MSL","official_statistic","n/a","BLR-064","Wikipedia infobox elevation (citing standard sources); B-SMILE DPR states ~900 m (BLR-024)."),
 R("elevation_MG_Road_area","Central Bengaluru (12.9716N, 77.5946E)",910,"m above MSL","experimentally_measured","n/a","BLR-033","Copernicus DEM GLO-90 via Open-Meteo elevation API; 90 m grid."),
 R("elevation_Koramangala","Koramangala (12.9352N, 77.6245E)",894,"m above MSL","experimentally_measured","n/a","BLR-033","As above."),
 R("elevation_HSR_Layout","HSR Layout (12.9116N, 77.6474E)",896,"m above MSL","experimentally_measured","n/a","BLR-033","As above."),
 R("elevation_Indiranagar","Indiranagar (12.9784N, 77.6408E)",904,"m above MSL","experimentally_measured","n/a","BLR-033","As above."),
 R("elevation_Whitefield","Whitefield (12.9698N, 77.7500E)",887,"m above MSL","experimentally_measured","n/a","BLR-033","As above."),
 R("elevation_Electronic_City","Electronic City (12.8452N, 77.6602E)",939,"m above MSL","experimentally_measured","n/a","BLR-033","As above."),
 R("elevation_Yelahanka","Yelahanka (13.1007N, 77.5963E)",905,"m above MSL","experimentally_measured","n/a","BLR-033","As above."),
 R("elevation_Hebbal","Hebbal (13.0358N, 77.5970E)",903,"m above MSL","experimentally_measured","n/a","BLR-033","As above."),
 R("elevation_Kengeri","Kengeri (12.9177N, 77.4838E)",806,"m above MSL","experimentally_measured","n/a","BLR-033","As above; lowest of 11 sampled points (south-west valley)."),
 R("elevation_Jayanagar","Jayanagar (12.9250N, 77.5938E)",923,"m above MSL","experimentally_measured","n/a","BLR-033","As above."),
 R("elevation_range_sampled_points","11 Bengaluru localities",None,"m above MSL","experimentally_measured","n/a","BLR-033","Range across 11 DEM sample points; core delivery zones (Koramangala/HSR/Indiranagar/Whitefield) all 887-904 m, i.e. <20 m relief between them.",lo=806,hi=939),
]
climate = [
 R("annual_rainfall_normal","Bengaluru city observatory (IMD)",1077.6,"mm/year","official_statistic","1991-2020","BLR-029","IMD climatological table 1991-2020; 62.6 rainy days (>=2.5 mm); 46.4 thunder days. 1981-2010 normal was 986.9 mm (BLR-031)."),
 R("annual_mean_tmax","Bengaluru city observatory (IMD)",29.8,"degC","official_statistic","1991-2020","BLR-029","Annual mean daily max; annual mean daily min 19.4 degC."),
 R("record_high_temperature","Bengaluru city observatory (IMD)",39.2,"degC","official_statistic",2016,"BLR-031","All-time record 39.2 degC on 25 Apr 2016."),
 R("monsoon_onset_normal_date","Bengaluru",None,"date","official_statistic","1961-2019","BLR-030","IMD new normal SW monsoon onset date: 3 June (old normal 2 June). Withdrawal normal not given for Bengaluru; NE monsoon (Oct-Nov) brings second rainfall peak."),
]
im_tmax=[28.4,30.9,33.4,34.1,33.1,29.7,28.3,28.1,28.6,28.5,27.4,26.9]; im_tmin=[16.1,17.6,20.2,22.1,21.8,20.6,20.1,20.0,20.0,19.8,18.3,16.4]
im_rain=[1.6,7.1,14.7,61.7,128.7,110.3,116.4,162.7,208.3,186.4,64.5,15.4]; im_rd=[0.2,0.3,1.1,4.0,7.5,6.8,8.0,10.2,9.5,9.6,4.2,1.3]; im_th=[0,0.3,1.7,7.2,10.9,4.4,2.9,4.7,6.3,7.0,1.0,0]
for i,m in enumerate(mon):
    n="IMD Bengaluru city observatory climatological table 1991-2020."
    climate.append(R(f"tmax_normal_{m}","Bengaluru city observatory (IMD)",im_tmax[i],"degC","official_statistic","1991-2020","BLR-029",n))
    climate.append(R(f"tmin_normal_{m}","Bengaluru city observatory (IMD)",im_tmin[i],"degC","official_statistic","1991-2020","BLR-029",n))
    climate.append(R(f"rainfall_normal_{m}","Bengaluru city observatory (IMD)",im_rain[i],"mm/month","official_statistic","1991-2020","BLR-029",n))
    climate.append(R(f"rainy_days_normal_{m}","Bengaluru city observatory (IMD)",im_rd[i],"days/month (>=2.5 mm)","official_statistic","1991-2020","BLR-029",n))
    climate.append(R(f"thunderstorm_days_normal_{m}","Bengaluru city observatory (IMD)",im_th[i],"days/month","official_statistic","1991-2020","BLR-029",n))
ops = [
 R("dark_store_count","Bengaluru, 7 apps (Blinkit 407, Zepto 200, JioMart 194, Flipkart Minutes 185, Instamart 183, BigBasket 167, DMart 11)",1347,"stores","experimentally_measured",2026,"BLR-034","Rewalto weekly scrape of app store-assignments by pin code, count of 4 Dec 2026; includes JioMart (Reliance stores fulfilling orders); a floor not a census. Top areas: Whitefield 36, KR Puram 30, HSR Layout 29."),
 R("dark_store_count","Bengaluru, 5 platforms (Blinkit 180, Zepto 177, Instamart 143, Flipkart Minutes 119, BigBasket 116)",735,"stores","news_reported",2026,"BLR-035","CLSA mapping reported by Mint, 26 Aug 2026; excludes Amazon and JioMart."),
 R("dark_store_count","Bengaluru, 5 platforms (Blinkit 165, Zepto 159, Instamart 116, BigBasket 95, Flipkart Minutes 94)",629,"stores","experimentally_measured",2026,"BLR-036","QuickCommerceMap July 2026 snapshot, 249 neighbourhoods; Oct 2026 edition reports 806 for same 5 platforms (BLR-037)."),
 R("dark_store_count","Bengaluru, 5 platforms",806,"stores","experimentally_measured",2026,"BLR-037","QuickCommerceMap October 2026 platform report."),
 R("dark_store_delivery_radius","Indian quick-commerce dark store",None,"km","assumed_in_source",2024,"BLR-038","JM Financial: each dark store serves customers within a radius of 2-3 km; distance typically not more than 3 km.",lo=2,hi=3,g="India"),
 R("quick_commerce_delivery_time","Indian quick-commerce order",15,"min","assumed_in_source",2024,"BLR-038","JM Financial: average ~15 min door delivery; pick/pack <1.5 min; ~6 SKUs/order; store 2,500-4,000 sq ft; 6,000+ SKUs.",g="India"),
 R("gig_workers_estimate","Bengaluru platform gig workers (all services)",275000,"workers","news_reported",2026,"BLR-039","Economic Times citing Karnataka government estimate (2.75 lakh in Bengaluru; ~5 lakh state-wide). Includes ride-hailing, e-commerce and food delivery, not only delivery riders."),
 R("gig_workers_estimate","Bengaluru gig workers",234000,"workers","survey_derived",2021,"BLR-040","ASSOCHAM/Primus Partners city estimate as cited in NITI Aayog (via secondary compilation GigKaro); not verified in the NITI report directly. Low reliability."),
 R("active_gig_workers_platform_reported","Karnataka (11 aggregators, 90-day active)",1219000,"workers","official_statistic",2026,"BLR-041","Moneycontrol from Karnataka Labour Dept records (May 2026); includes multi-homing duplicates; state not city."),
 R("active_gig_workers_platform_reported","Karnataka",700000,"workers","news_reported",2026,"BLR-042","The Hindu (Apr 2026): platforms' data ~7 lakh active; officials flag overlaps."),
 R("gig_insurance_scheme_registrations","Bengaluru Urban",10815,"workers","news_reported",2026,"BLR-043","Moneycontrol Oct 2026 (state total 30,256); Bangalore Mirror Apr 2026 reported 9,759 for Bengaluru. Shows registration << workforce."),
 R("eshram_platform_worker_registrations","Karnataka",5668,"workers","official_statistic",2025,"BLR-044","Rajya Sabha Unstarred Q76 (29 Jan 2026), as on 31 Mar 2025. Severe undercount vs estimates."),
 R("ev_share_online_food_deliveries","Bengaluru food delivery (Zomato/Eternal)",25,"% of deliveries","news_reported",2025,"BLR-045","Mint, May 2025, quoting Eternal CSO: 'over 25% of online food deliveries in Bengaluru are made on EVs'. Company claim; definition not stated."),
 R("ev_share_food_orders_national","Zomato (Eternal) India",13.5,"% of food orders","manufacturer_claimed","FY2026","BLR-046","Eternal Annual Report 2025-26; monthly active EV delivery fleet 63,435 (Mar 2026). National, not Bengaluru.",g="India"),
 R("yulu_fleet_bengaluru","Yulu shared e-2W (DeX etc.)",22500,"vehicles","manufacturer_claimed",2026,"BLR-047","Business Standard Apr 2026 citing Yulu; target 35,000-40,000; 16 Yulu Centres, 700 Yulu Zones in Bengaluru."),
 R("yulu_deliveries_bengaluru_monthly","Yulu riders, Bengaluru",8500000,"deliveries/month","manufacturer_claimed",2026,"BLR-047","March 2026 (~300,000/day); company says 1 in 3 delivery vehicles at Bengaluru dark stores is a Yulu."),
 R("yulu_share_dark_store_fleet","Yulu, operational areas (all cities)",35,"% of rider fleet at dark stores","manufacturer_claimed",2025,"BLR-048","Yulu blog: 'average fleet share of over 35% at dark stores in its operational areas' (lower bound)."),
 R("yulu_dex_speed_cap","Yulu DeX e-2W (low-speed)",25,"km/h","news_reported",2025,"BLR-045","Rider quoted in Mint: speed capped at 25 km/h; rider target 36 deliveries/day vs 52 on petrol bike (anecdote)."),
 R("swap_station_distance_to_hubs","Yuma (Yulu-Magna JV) swap stations",None,"km","manufacturer_claimed",2025,"BLR-045","Placed within 0.2-2 km of high-demand delivery hubs; ~300 stations (May 2025); in-store swaps raise order fulfilment 10-15%.",lo=0.2,hi=2,g="India"),
 R("yuma_swap_stations","Yuma Energy network (18 cities, HQ Bengaluru)",400,"stations","news_reported",2026,"BLR-049","TechCrunch Aug 2026: >400 stations, >2,500 charging units, ~100,000 batteries; city split not given.",g="India"),
 R("bescom_swap_kiosks","BESCOM offices, Bengaluru (PPP)",8,"kiosks commissioned","news_reported",2026,"BLR-050","The Hindu Jun 2026: 20 planned, 8 commissioned; popular with food-delivery riders.",hi=20),
 R("public_ev_charging_points","Bengaluru",1091,"chargers","experimentally_measured",2026,"BLR-051","ChargeBuddy aggregator (BEE list + networks + OSM), Dec 2026; 69 DC >=25 kW; ~1,000 support 2W. Low reliability; conflicts with ChargeRadar 599 (BLR-052)."),
 R("public_ev_charging_points","Bengaluru",599,"charging/swap points","experimentally_measured",2026,"BLR-052","ChargeRadar aggregator: 154 DC, 410 AC, 37 swap stations. Low reliability."),
 R("rider_daily_distance","Delivery riders, Bengaluru Urban (n=350)",98.9,"km/day","survey_derived",2026,"BLR-014","Satyan & Kadrolkar 2026 (AIJFR), quota sample (61.7% EV by design); SD 19.7 km."),
 R("rider_daily_hours","Delivery riders, Bengaluru Urban (n=350)",9.2,"h/day","survey_derived",2026,"BLR-014","SD 1.7; 26 working days/month."),
 R("ev_rider_charging_swap_time","EV delivery riders, Bengaluru Urban",38,"min/day","survey_derived",2026,"BLR-014","Self-reported time lost to charging/swapping; mean 2.6 km travel to a charge/swap point; only 11.7% rate infrastructure adequate."),
 R("ev_rider_distance_to_charge_point","EV delivery riders, Bengaluru Urban",2.6,"km","survey_derived",2026,"BLR-014","Self-reported mean."),
 R("rider_energy_cost_petrol","Petrol delivery riders, Bengaluru Urban",7415,"INR/month","survey_derived",2026,"BLR-014","vs EV owned 1,337, EV leased 1,525 INR/month; EV lease rent 5,066 INR/month."),
 R("zypp_fleet_total","Zypp Electric (NCR, Bengaluru, Mumbai + others)",31000,"vehicles","manufacturer_claimed",2026,"BLR-069","Company website: 31,000+ e-2W fleet, 1,000+ 3W cargo; entered Bengaluru FY2022-23. City split not disclosed.",g="India"),
 R("battery_smart_swap_stations_total","Battery Smart (India, 50+ cities)",1600,"stations","manufacturer_claimed",2025,"BLR-070","Impact Report 2025: 1,600+ partner swap stations; Bengaluru station count not disclosed.",g="India"),
 R("public_charging_stations_state","Karnataka (BESCOM EV portal)",5900,"stations","official_statistic",2026,"BLR-071","BESCOM land-aggregator portal headline: 5,900+ public charging stations and 200+ battery swapping stations in Karnataka; Bengaluru share not given (press reports ~75% in Bengaluru).",g="Karnataka"),
 R("gig_insurance_scheme_registrations","Bengaluru Urban",9759,"workers","news_reported",2026,"BLR-056","Bangalore Mirror Apr 2026 quoting Labour Minister (32% of state 30,256)."),
 R("rider_working_hours_food_grocery","Food & grocery delivery workers, Bengaluru (n=12 diaries)",12.8,"h/day","survey_derived",2022,"BLR-053","Dvara Research diaries study (2022 fieldwork): 3.5 h/day waiting; daily platform earnings INR 1,300, fuel INR 333/day. Very small sample."),
]
safety = []
btp = {2018:(4611,663,686),2019:(4688,744,766),2020:(3236,622,647),2021:(3213,621,654),2022:(3822,752,772),2023:(4974,882,910),2024:(4769,869,894),2025:(4893,843,878)}
for y,(a,f,k) in btp.items():
    safety.append(R("road_accidents_total","Bengaluru city (BTP jurisdiction)",a,"accidents/year","official_statistic",y,"BLR-015","BTP historic statement 1976-2026 (page accessed Dec 2026). Fatal accidents = %d." % f))
    safety.append(R("road_accident_deaths","Bengaluru city (BTP jurisdiction)",k,"persons killed/year","official_statistic",y,"BLR-015","BTP historic statement."))
safety += [
 R("road_accidents_total","Bengaluru city (BTP press note)",4784,"accidents/year","official_statistic",2024,"BLR-016","BTP New Year press note 2024: 871 fatal, 893 killed, 4,052 injured; differs slightly from BTP historic table (4,769/894) - later revision."),
 R("pedestrian_deaths","Bengaluru city",233,"persons/year","official_statistic",2024,"BLR-016","2023: 287; 2022: 248."),
 R("self_accident_deaths","Bengaluru city (single-vehicle crashes)",212,"persons/year","official_statistic",2024,"BLR-016","2023: 209; 2022: 177."),
 R("road_accidents_total","Bengaluru (MoRTH Road Accidents in India 2025)",5459,"accidents/year","news_reported",2025,"BLR-018","NIE/Deccan Herald citing MoRTH report: 999 deaths, 4,825 injuries; 2nd among 50 million-plus cities. Conflicts with BTP 4,893/878 for 2025 (different jurisdiction/compilation)."),
 R("road_accident_deaths","Bengaluru (MoRTH Road Accidents in India 2025)",999,"persons killed/year","news_reported",2025,"BLR-018","See above."),
 R("two_wheeler_involved_accidents","Bengaluru (MoRTH 2025)",2552,"accidents/year","news_reported",2025,"BLR-018","Highest among million-plus cities; 2W = 49.3% of accidents across those cities."),
 R("two_wheeler_share_accidents","Karnataka (all districts)",54.48,"% of accidents","official_statistic",2024,"BLR-055","Karnataka Police 'Road Accidents in Karnataka 2024': 2W share of killed 56.61%; 2W riders = 46.0% of deaths.",g="Karnataka"),
 R("accident_share_1800_2100","Karnataka",21.56,"% of accidents","official_statistic",2024,"BLR-055","Highest 3-h block; 15:00-18:00 = 17.37%.",g="Karnataka"),
 R("delivery_person_victim_accidents","Bengaluru",27,"accidents (3 years)","news_reported","2023-2025","BLR-054","The Hindu Nov 2025: 'at least 27 accidents over the last three years where delivery persons have been victims'; no official delivery-rider crash series exists."),
 R("speeding_prevalence","Bengaluru Metropolitan Region (observed vehicles)",31,"% above posted limit","experimentally_measured",2022,"BLR-017","BIGRS roadside observation; night (21:30-24:00) 36%, median 55 km/h."),
]
files = {"BLR_traffic_speeds.csv": speeds, "BLR_city_profile.csv": city, "BLR_climate.csv": climate, "BLR_delivery_operations.csv": ops, "BLR_road_safety.csv": safety}
for fn, rows in files.items():
    with open(os.path.join(D, fn), "w", newline="") as f:
        w = csv.writer(f); w.writerow(HDR)
        for r in rows: w.writerow(["" if x is None else x for x in r])
        if fn == "BLR_climate.csv":
            for r in csv.reader(open(OM)): w.writerow(r)
    print(fn, len(rows))
