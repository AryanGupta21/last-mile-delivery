"""Aggregate Open-Meteo (ERA5-based) daily archive for central Bengaluru into monthly
climatology 2016-2025. Usage: python3 -I blr_climate_monthly.py <input_json> <output_csv>"""
import json, sys, csv, statistics
from collections import defaultdict
src, out = sys.argv[1], sys.argv[2]
d = json.load(open(src))["daily"]
by_m = defaultdict(lambda: defaultdict(list))
precip_month_year = defaultdict(float)
hot_days = defaultdict(int)
years = set()
for i, t in enumerate(d["time"]):
    y, m = int(t[:4]), int(t[5:7]); years.add(y)
    for k in ("temperature_2m_max", "temperature_2m_min", "temperature_2m_mean", "relative_humidity_2m_mean"):
        v = d[k][i]
        if v is not None: by_m[m][k].append(v)
    p = d["precipitation_sum"][i]
    if p is not None:
        precip_month_year[(y, m)] += p
        if p >= 2.5: by_m[m]["rainy_days"].append(1)
    tx = d["temperature_2m_max"][i]
    if tx is not None and tx >= 35: hot_days[m] += 1
ny = len(years)
with open(out, "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["month", "tmax_mean_C", "tmin_mean_C", "tmean_C", "tmax_abs_C", "tmin_abs_C", "rh_mean_pct", "precip_mean_mm", "precip_min_year_mm", "precip_max_year_mm", "rainy_days_ge2.5mm_per_year", "days_tmax_ge35_per_year", "n_years"])
    for m in range(1, 13):
        b = by_m[m]
        pm = [precip_month_year[(y, m)] for y in sorted(years)]
        w.writerow([m, round(statistics.mean(b["temperature_2m_max"]), 1), round(statistics.mean(b["temperature_2m_min"]), 1),
                    round(statistics.mean(b["temperature_2m_mean"]), 1), round(max(b["temperature_2m_max"]), 1), round(min(b["temperature_2m_min"]), 1),
                    round(statistics.mean(b["relative_humidity_2m_mean"]), 0), round(statistics.mean(pm), 0), round(min(pm), 0), round(max(pm), 0),
                    round(len(b["rainy_days"]) / ny, 1), round(hot_days[m] / ny, 1), ny])
    ann = [sum(precip_month_year[(y, m)] for m in range(1, 13)) for y in sorted(years)]
    print("annual precip by year:", [round(a) for a in ann], "mean", round(statistics.mean(ann)))
