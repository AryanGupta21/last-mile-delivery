#!/usr/bin/env python3
"""Build dashboard JSON from repo secondary tables plus dashboard/data_supplement.

Run:  python3 -I dashboard/build_data.py     (standard library only; reads, never executes, data)

Reads  : data/secondary/*.csv, registry/source_registry.csv,
         docs/simulation_parameter_inventory.csv (verification status by record_id),
         dashboard/data_supplement/*.csv
Writes : dashboard/public/data/{cost,charging,adoption,context,sim_params,sources}.json
         dashboard/public/data/manifest.json (row counts used by the tests)
Rules  : rows whose inventory claim_check starts with "hold" are excluded.
         Supplement rows are marked verification = supplement-read.
         Pending rows keep an "unverified" badge. Midpoints/calculated rows get a "derived" flag.
         Values are never averaged or merged; disagreeing rows stay side by side.
"""
import csv
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SEC = os.path.join(ROOT, "data", "secondary")
SUP = os.path.join(HERE, "data_supplement")
OUT = os.path.join(HERE, "public", "data")

DERIVED_RE = re.compile(r"midpoint|mid-point|calculated|our division|derived|computed|converted", re.I)
# Known issues surfaced in the UI (see reports/verification.md).
EXCLUDE_PARAMS = {"annual_partner_km"}  # Swiggy mileage: 24 bn vs 1.24 bn conflict, excluded by verification.md

# which table feeds which dataset: stem -> optional predicate on row
def any_(r): return True
def param_in(*names):
    return lambda r: r["parameter"] in names
def param_prefix(*pre):
    return lambda r: r["parameter"].startswith(pre)

DATASETS = {
    "cost": {
        "TCO_published_results": any_, "TCO_cost_inputs": any_, "TCO_rider_economics": any_,
        "CHG_tariffs": any_, "CHG_combustion": any_,
        "CHG_emission_factors": param_prefix("grid_emission", "grid_wtt", "tailpipe_co2", "lifecycle_ghg", "ice_2w_fleet", "e2w_energy"),
        "CHG_efficiency": any_,
        "MKT_vehicle_specs": param_in("energy_consumption", "fuel_economy_claimed", "fuel_economy_owner_reported",
                                      "fuel_economy_tested", "fuel_consumption_median", "price_ex_showroom", "payload"),
    },
    "charging": {
        "CHG_charging_infrastructure": any_, "MKT_ev_registrations_fleet": any_, "CHG_swapping_params": param_in(
            "battery_swapping_stations", "evs_served_by_swapping", "battery_swapping_units", "swaps_per_station_per_day",
            "swaps_per_month", "daily_swaps_network"),
        "BLR_delivery_operations": param_in("public_ev_charging_points", "bescom_swap_kiosks", "yuma_swap_stations",
                                            "battery_smart_swap_stations_total"),
        "MKT_launch_specs": param_in(),
    },
    "adoption": {
        "IND_rider_survey_findings": any_, "IND_customer_wtp": any_, "IND_company_ev_pledges": any_,
        "BLR_delivery_operations": param_in("ev_share_online_food_deliveries", "ev_share_food_orders_national",
                                            "ev_rider_charging_swap_time", "ev_rider_distance_to_charge_point",
                                            "yulu_fleet_bengaluru", "yulu_deliveries_bengaluru_monthly",
                                            "yulu_share_dark_store_fleet", "zypp_fleet_total"),
        "MKT_ev_registrations_fleet": param_prefix("delivery_fleet_"),
    },
    "context": {
        "BLR_hourly_speed_profile": any_, "BLR_traffic_speeds": any_, "BLR_city_profile": any_,
        "BLR_delivery_operations": any_, "DEM_waiting": any_,
    },
    "sim_params": {
        "CHG_charging_params": any_, "CHG_swapping_params": any_, "DEM_distribution_parameters": any_, "DEM_waiting": any_,
        "MKT_vehicle_specs": param_in("battery_capacity", "energy_consumption", "payload", "range_real_world",
                                      "range_certified", "range_idc"),
        "SIM_model_coefficients": param_in("e2w_energy_consumption_city", "e3w_energy_consumption_city",
                                           "e2w_energy_consumption_real_world_cycle", "e3w_energy_consumption_measured",
                                           "e_cargo_bike_energy_consumption", "e_van_energy_consumption"),
    },
}
SUPPLEMENT_FILES = {"supplement_cost.csv": ["cost"], "supplement_charging.csv": ["charging"],
                    "supplement_adoption.csv": ["adoption"]}

SIM_MISSING = [
    ("order_arrival_rate_per_hour", "Bengaluru dark-store zone order arrivals (no order logs in repo; G-series fieldwork gap)"),
    ("usable_battery_fraction_and_reserve", "usable kWh after reserve for delivery e-2W (installed kWh only)"),
    ("loaded_delivery_wh_per_km_bengaluru", "metered Wh/km on Bengaluru delivery shifts (only road tests and city-cycle estimates)"),
    ("compatible_charger_ports_per_dark_store", "number and power of ports available to riders per dark store"),
    ("charged_pack_stock_per_swap_station", "active charged packs per swap station and recharge power"),
    ("swap_station_service_time_bengaluru", "observed swap time and queue at Bengaluru stations (operator claims only)"),
    ("order_deadline_distribution", "promised-time distribution per segment in Bengaluru"),
    ("rider_net_hourly_earnings_by_vehicle_bengaluru", "matched-shift net earnings per online hour"),
]


def read_csv(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def num(s):
    s = (s or "").strip()
    if s == "":
        return None
    try:
        f = float(s)
        return int(f) if f == int(f) and "e" not in s.lower() and "." not in s else f
    except ValueError:
        return s


def status_from_claim(claim_check):
    c = (claim_check or "").lower()
    if c.startswith("hold"):
        return "held"
    if c.startswith("selected value checked"):
        return "checked"
    return "unverified"


def load_inventory():
    inv = {}
    for r in read_csv(os.path.join(ROOT, "docs", "simulation_parameter_inventory.csv")):
        inv[r["record_id"]] = r
    return inv


def load_registry():
    return {r["source_id"]: r for r in read_csv(os.path.join(ROOT, "registry", "source_registry.csv"))}


def record_from_row(stem, idx, row, inv, origin="repo"):
    rid = f"{stem}-{idx:04d}"
    claim = ""
    verification = "unverified"
    ev_class = ""
    if origin == "repo":
        meta = inv.get(rid)
        if meta is None:
            raise SystemExit(f"no inventory row for {rid}")
        if meta["source_file"].replace("\\", "/").split("/")[-1] != stem + ".csv":
            raise SystemExit(f"inventory source_file mismatch for {rid}")
        claim = meta["claim_check"]
        verification = status_from_claim(claim)
        ev_class = meta.get("evidence_class", "")
    else:
        verification = row.get("verification", "supplement-read")
    flags = []
    if DERIVED_RE.search(row.get("notes", "")):
        flags.append("derived")
    if row["source_id"] == "CHG-003":
        flags.append("cea_vintage_pending")
    if row["parameter"].startswith("grid_emission_factor") and row["source_id"] in ("CHG-002", "CHG-003"):
        flags.append("cea_vintage_pending")
    year = row["year"].strip()
    if not year:
        year = "unknown"  # source gives no year; shown as unknown, never guessed
        flags.append("year_unknown")
    flags = sorted(set(flags))
    rec = {
        "id": rid if origin == "repo" else f"{stem}-{idx:04d}",
        "parameter": row["parameter"],
        "entity": row["vehicle_or_entity"],
        "value": num(row["value"]),
        "low": num(row["low"]),
        "high": num(row["high"]),
        "unit": row["unit"],
        "value_type": row["value_type"],
        "geography": row["geography"],
        "year": year,
        "source_id": row["source_id"],
        "notes": row["notes"],
        "verification": verification,
        "origin": origin,
        "claim_check": claim,
        "evidence_class": ev_class,
        "flags": flags,
    }
    if origin == "supplement":
        rec["retrieval_id"] = row.get("retrieval_id", "")
    return rec


def parse_notes():
    """Bullets under '## Excluded rows' and '## Quality limits' in DATA_NOTES.md, for the Limitations block."""
    path = os.path.join(HERE, "DATA_NOTES.md")
    out, cur = {}, None
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            if line.startswith("## "):
                cur = line[3:].strip()
                out[cur] = []
            elif cur and line.startswith("- "):
                out[cur].append(line[2:].strip())
    return {k: v for k, v in out.items() if k in ("Excluded rows", "Quality limits")}


def main():
    os.makedirs(OUT, exist_ok=True)
    inv = load_inventory()
    reg = load_registry()
    sup_reg = {r["source_id"]: r for r in read_csv(os.path.join(SUP, "source_registry_supplement.csv"))}

    outputs = {k: [] for k in DATASETS}
    manifest = {"tables": {}, "excluded": [], "supplement": {}, "datasets": {}}
    used_sources = {}
    table_cache = {}

    def table(stem):
        if stem not in table_cache:
            table_cache[stem] = read_csv(os.path.join(SEC, stem + ".csv"))
        return table_cache[stem]

    for ds, tables in DATASETS.items():
        for stem, pred in tables.items():
            rows = table(stem)
            used = excl = 0
            for i, row in enumerate(rows, start=1):
                if not pred(row):
                    continue
                rec = record_from_row(stem, i, row, inv)
                if rec["verification"] == "held":
                    excl += 1
                    manifest["excluded"].append({"id": rec["id"], "dataset": ds, "reason": rec["claim_check"]})
                    continue
                if row["parameter"] in EXCLUDE_PARAMS:
                    excl += 1
                    manifest["excluded"].append({"id": rec["id"], "dataset": ds, "reason": "known conflict, excluded per reports/verification.md"})
                    continue
                outputs[ds].append(rec)
                used += 1
            manifest["tables"].setdefault(ds, {})[stem] = {"rows_in_csv": len(rows), "included": used, "held_or_excluded": excl}

    # supplement
    for fname, dss in SUPPLEMENT_FILES.items():
        rows = read_csv(os.path.join(SUP, fname))
        stem = fname[:-4]
        manifest["supplement"][fname] = len(rows)
        for i, row in enumerate(rows, start=1):
            rec = record_from_row(stem, i, row, inv, origin="supplement")
            for ds in dss:
                outputs[ds].append(rec)
                if ds == "cost" and row["parameter"].startswith("pm_edrive"):
                    pass

    # OSM station list
    stations = read_csv(os.path.join(SEC, "CHG_bengaluru_charging_stations.csv"))
    osm = []
    for s in stations:
        osm.append({k: (num(v) if k in ("lat", "lon") else v) for k, v in s.items()
                    if k in ("osm_type", "osm_id", "lat", "lon", "name", "operator", "brand", "capacity", "motorcycle",
                             "scooter", "motorcar", "bicycle", "battery_swapping", "sockets", "fee", "access",
                             "opening_hours", "check_date", "osm_data_timestamp", "retrieved_date")})
    with open(os.path.join(SEC, "CHG_bengaluru_charging_stations.json"), encoding="utf-8") as f:
        osm_json = json.load(f)
    osm_json_n = len(osm_json["stations"])
    if osm_json_n != osm_json.get("count") or osm_json_n != len(stations):
        raise SystemExit("OSM csv/json mismatch")
    manifest["osm"] = {"csv_rows": len(stations), "json_objects": osm_json_n}

    # sim missing list
    for ds, recs in outputs.items():
        for r in recs:
            sid = r["source_id"]
            if sid in sup_reg:
                used_sources[sid] = {"source_id": sid, "title": sup_reg[sid]["title"], "publisher": sup_reg[sid]["publisher"],
                                     "url": sup_reg[sid]["url"], "publication_date": sup_reg[sid]["publication_date"],
                                     "access_date": sup_reg[sid]["access_date"], "quality_tier": sup_reg[sid]["quality_tier"],
                                     "origin": "supplement", "geography": ""}
            elif sid in reg:
                g = reg[sid]
                used_sources[sid] = {"source_id": sid, "title": g["title"], "publisher": g["authors_or_org"],
                                     "url": g["url"], "publication_date": g["publication_date"],
                                     "access_date": g["accessed_date"], "quality_tier": g["source_type"],
                                     "reliability": g["reliability"], "origin": "repo", "geography": g["geography"]}
            else:
                raise SystemExit(f"unresolved source_id {sid} in {r['id']}")
    used_sources["OSM"] = {"source_id": "OSM", "title": "OpenStreetMap charging-station extract (Overpass API, 15 Dec 2026)",
                           "publisher": "OpenStreetMap contributors (ODbL 1.0)", "url": "https://www.openstreetmap.org/copyright",
                           "publication_date": "2026-12-15", "access_date": "2026-12-15", "quality_tier": "dataset",
                           "origin": "repo", "geography": "Bengaluru"}

    meta_common = {
        "built_from": "data/secondary + dashboard/data_supplement",
        "credit": "Dataset compiled by Aryan Gupta (AryanGupta21/last-mile-delivery); map data (c) OpenStreetMap contributors, ODbL",
    }
    for ds, recs in outputs.items():
        payload = {"meta": dict(meta_common, dataset=ds), "records": recs}
        if ds == "charging":
            payload["osm_stations"] = {"note": "Partial extract of OpenStreetMap objects tagged as charging stations in a bounding box; NOT a count of stations. 15 Dec 2026.",
                                       "licence": "ODbL 1.0 - (c) OpenStreetMap contributors", "objects": osm}
        if ds == "sim_params":
            payload["missing"] = [{"parameter": p, "need": n} for p, n in SIM_MISSING]
        with open(os.path.join(OUT, ds + ".json"), "w", encoding="utf-8") as f:
            json.dump(payload, f, indent=1, ensure_ascii=False)
        manifest["datasets"][ds] = {"records": len(recs),
                                    "repo": sum(1 for r in recs if r["origin"] == "repo"),
                                    "supplement": sum(1 for r in recs if r["origin"] == "supplement")}

    with open(os.path.join(OUT, "sources.json"), "w", encoding="utf-8") as f:
        json.dump({"meta": meta_common, "sources": sorted(used_sources.values(), key=lambda s: s["source_id"])}, f, indent=1, ensure_ascii=False)
    with open(os.path.join(OUT, "limitations.json"), "w", encoding="utf-8") as f:
        json.dump({"source": "dashboard/DATA_NOTES.md", "sections": parse_notes()}, f, indent=1, ensure_ascii=False)
    with open(os.path.join(OUT, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=1, ensure_ascii=False)
    print(json.dumps(manifest["datasets"], indent=1), "sources:", len(used_sources), "excluded:", len(manifest["excluded"]))


if __name__ == "__main__":
    sys.exit(main())
