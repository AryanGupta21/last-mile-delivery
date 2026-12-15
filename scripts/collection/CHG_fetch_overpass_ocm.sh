#!/bin/sh
# CHG track: fetch Bengaluru charging stations from OSM Overpass API and try OpenChargeMap.
# Usage: sh scripts/collection/CHG_fetch_overpass_ocm.sh
set -e
BASE=/Users/aryangupta/Developer/last-mile-delivery/data/raw/CHG
D=2026-12-15
# Bengaluru bbox approx (BBMP + periphery): S 12.80, W 77.40, N 13.20, E 77.85
Q='[out:json][timeout:120];(node["amenity"="charging_station"](12.80,77.40,13.20,77.85);way["amenity"="charging_station"](12.80,77.40,13.20,77.85);relation["amenity"="charging_station"](12.80,77.40,13.20,77.85););out center tags;'
curl -s -A "research-script/1.0" --data-urlencode "data=$Q" https://overpass-api.de/api/interpreter -o "$BASE/overpass_blr_$D/overpass_charging_blr.json"
echo "overpass bytes: $(wc -c < "$BASE/overpass_blr_$D/overpass_charging_blr.json")"
# OpenChargeMap: try without key (API now requires key; record response)
curl -s -A "research-script/1.0" -w "\nHTTP %{http_code}\n" "https://api.openchargemap.io/v3/poi/?output=json&countrycode=IN&latitude=12.9716&longitude=77.5946&distance=30&distanceunit=KM&maxresults=500" -o "$BASE/ocm_blr_$D/ocm_blr_nokey.json" > "$BASE/ocm_blr_$D/ocm_http_status.txt" || true
cat "$BASE/ocm_blr_$D/ocm_http_status.txt"; head -c 400 "$BASE/ocm_blr_$D/ocm_blr_nokey.json"
