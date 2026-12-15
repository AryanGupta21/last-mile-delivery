"""Build schema-compliant BLR secondary CSVs from raw extracts.
- data/raw/BLR/tomtom_2025/bengaluru_hourly_profile_2025.csv -> data/secondary/BLR_hourly_speed_profile.csv
- data/raw/BLR/open_meteo_archive/monthly_climatology_2016_2025.csv -> rows appended by caller (returned to stdout as CSV)
Usage: python3 -I blr_build_hourly_and_climate.py <tomtom_profile_csv> <out_hourly_csv> <openmeteo_monthly_csv> <out_openmeteo_rows_csv>"""
import sys, csv
HDR = ["parameter","vehicle_or_entity","value","low","high","unit","value_type","geography","year","source_id","notes"]
tt, out_h, om, out_om = sys.argv[1:5]
with open(tt) as f, open(out_h, "w", newline="") as g:
    w = csv.writer(g); w.writerow(HDR)
    for r in csv.DictReader(f):
        area = "TomTom 'city' (central area)" if r["area"] == "center" else "TomTom 'metro' (wider metropolitan area)"
        base = f"Probe-vehicle (mostly car/navigation-device) data, {r['daytype']} mean of hourly values, local hour starting {int(r['hour']):02d}:00; extracted from embedded page data (weekHour series) and averaged across days by scripts/collection/blr_tomtom_profiles.py. Not two-wheeler specific."
        w.writerow([f"avg_speed_{r['daytype']}_h{int(r['hour']):02d}", f"Bengaluru road network, {area}", r["speed_kmh"], "", "", "km/h", "experimentally_measured", "Bengaluru", 2025, "BLR-001", base])
        w.writerow([f"congestion_level_{r['daytype']}_h{int(r['hour']):02d}", f"Bengaluru road network, {area}", r["congestion_pct"], "", "", "% extra travel time vs free flow", "experimentally_measured", "Bengaluru", 2025, "BLR-001", base])
        w.writerow([f"freeflow_speed_{r['daytype']}_h{int(r['hour']):02d}", f"Bengaluru road network, {area}", r["freeflow_kmh"], "", "", "km/h", "experimentally_measured", "Bengaluru", 2025, "BLR-001", base])
mn = ["jan","feb","mar","apr","may","jun","jul","aug","sep","oct","nov","dec"]
with open(om) as f, open(out_om, "w", newline="") as g:
    w = csv.writer(g)
    for r in csv.DictReader(f):
        m = mn[int(r["month"]) - 1]
        note = "Open-Meteo historical archive (ERA5-based reanalysis grid cell ~12.97N 77.56E, model elevation 910 m), mean over 2016-2025; computed by scripts/collection/blr_climate_monthly.py. Reanalysis, not station observation."
        w.writerow([f"tmax_mean_{m}", "Bengaluru (central grid cell)", r["tmax_mean_C"], "", r["tmax_abs_C"], "degC", "modelled_estimate", "Bengaluru", "2016-2025", "BLR-032", note + " high = highest daily max in period."])
        w.writerow([f"tmin_mean_{m}", "Bengaluru (central grid cell)", r["tmin_mean_C"], r["tmin_abs_C"], "", "degC", "modelled_estimate", "Bengaluru", "2016-2025", "BLR-032", note + " low = lowest daily min in period."])
        w.writerow([f"precip_monthly_total_{m}", "Bengaluru (central grid cell)", r["precip_mean_mm"], r["precip_min_year_mm"], r["precip_max_year_mm"], "mm/month", "modelled_estimate", "Bengaluru", "2016-2025", "BLR-032", note + " low/high = driest/wettest year for that month."])
        w.writerow([f"days_tmax_ge_35C_{m}", "Bengaluru (central grid cell)", r["days_tmax_ge35_per_year"], "", "", "days/month", "modelled_estimate", "Bengaluru", "2016-2025", "BLR-032", note])
        w.writerow([f"rh_mean_{m}", "Bengaluru (central grid cell)", r["rh_mean_pct"], "", "", "%", "modelled_estimate", "Bengaluru", "2016-2025", "BLR-032", note])
