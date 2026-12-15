"""CHG track: convert Overpass JSON (amenity=charging_station, Bengaluru bbox) into CSV + JSON.
Usage: python3 -I scripts/collection/CHG_process_overpass.py <overpass_json> <out_csv> <out_json>
Data (c) OpenStreetMap contributors, ODbL 1.0.
"""
import json, sys, csv
src, out_csv, out_json = sys.argv[1:4]
d = json.load(open(src))
ts = d.get("osm3s", {}).get("timestamp_osm_base", "")
rows = []
for e in d["elements"]:
    t = e.get("tags", {})
    lat = e.get("lat", e.get("center", {}).get("lat"))
    lon = e.get("lon", e.get("center", {}).get("lon"))
    sockets = ";".join(f"{k}={v}" for k, v in sorted(t.items()) if k.startswith("socket:"))
    swap = t.get("charging_station:battery_swapping", t.get("battery_swapping", ""))
    rows.append({
        "osm_type": e["type"], "osm_id": e["id"], "lat": lat, "lon": lon,
        "name": t.get("name", t.get("name:en", "")), "operator": t.get("operator", ""),
        "brand": t.get("brand", ""), "capacity": t.get("capacity", ""),
        "motorcycle": t.get("motorcycle", ""), "scooter": t.get("scooter", ""),
        "motorcar": t.get("motorcar", ""), "bicycle": t.get("bicycle", ""),
        "battery_swapping": swap, "sockets": sockets, "fee": t.get("fee", ""),
        "access": t.get("access", ""), "opening_hours": t.get("opening_hours", ""),
        "check_date": t.get("check_date", ""),
        "source": "OpenStreetMap via Overpass API (overpass-api.de); query amenity=charging_station bbox 12.80,77.40,13.20,77.85",
        "licence": "ODbL 1.0 - (c) OpenStreetMap contributors",
        "osm_data_timestamp": ts, "retrieved_date": "2026-12-15",
    })
rows.sort(key=lambda r: (r["operator"], r["name"], r["osm_id"]))
with open(out_csv, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
json.dump({"licence": "ODbL 1.0 - (c) OpenStreetMap contributors", "source": "Overpass API", "osm_data_timestamp": ts,
           "retrieved_date": "2026-12-15", "count": len(rows), "stations": rows}, open(out_json, "w"), indent=1, ensure_ascii=False)
from collections import Counter
print("n", len(rows))
print("operators", Counter(r["operator"] or "(none)" for r in rows).most_common())
print("swap", Counter(r["battery_swapping"] for r in rows))
print("motorcycle/scooter yes", sum(1 for r in rows if "yes" in (r["motorcycle"], r["scooter"])))
print("with sockets", sum(1 for r in rows if r["sockets"]))
