"""From decoded TomTom JSON, print summary values and build hourly weekday/weekend profiles.
Usage: python3 -I blr_tomtom_profiles.py <decoded_json> <out_weekhour_csv> <out_profile_csv>"""
import sys, json, csv, statistics
d = json.load(open(sys.argv[1]))["CityBentoBox"]
for yr, key in (("2025", "currentData"), ("2024", "previousData")):
    for area in ("center", "metro"):
        a = d[key][area]["all"]
        print(yr, area, "base", a["base"], "am", {k: a["am"][k] for k in ("time","c","v","fv")}, "pm", {k: a["pm"][k] for k in ("time","c","v","fv")})
        print("   monthly c:", [m["c"] for m in a["monthly"]], " v:", [m["v"] for m in a["monthly"]])
        if "worstDay" in a: print("   worst", a["worstDay"]["time"], a["worstDay"]["c"])
days = ["MONDAY","TUESDAY","WEDNESDAY","THURSDAY","FRIDAY","SATURDAY","SUNDAY"]
with open(sys.argv[2], "w", newline="") as f:
    w = csv.writer(f); w.writerow(["year","area","day","hour","congestion_pct","speed_kmh","freeflow_kmh"])
    for area in ("center","metro"):
        for r in d["currentData"][area]["all"]["weekHour"]:
            day, h = r["time"].split("-"); w.writerow([2025, area, day, int(h), r["c"], r["v"], r["fv"]])
with open(sys.argv[3], "w", newline="") as f:
    w = csv.writer(f); w.writerow(["area","daytype","hour","speed_kmh","congestion_pct","freeflow_kmh"])
    for area in ("center","metro"):
        wh = d["currentData"][area]["all"]["weekHour"]
        for dt, ds in (("weekday", days[:5]), ("weekend", days[5:])):
            for h in range(24):
                rows = [r for r in wh if r["time"].split("-")[0] in ds and int(r["time"].split("-")[1]) == h]
                w.writerow([area, dt, h, round(statistics.mean(r["v"] for r in rows),1), round(statistics.mean(r["c"] for r in rows),1), round(statistics.mean(r["fv"] for r in rows),1)])
