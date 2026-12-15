# Data notes

Built by `build_data.py` from `data/secondary/*.csv`, `docs/simulation_parameter_inventory.csv` (status) and
`dashboard/data_supplement/*.csv`. Row counts per table are in `public/data/manifest.json`.

## Datasets

| File | Repo tables used | Supplement | Records (repo + supplement) |
|---|---|---|---|
| cost.json | TCO_published_results, TCO_cost_inputs, TCO_rider_economics, CHG_tariffs, CHG_combustion, CHG_efficiency, selected CHG_emission_factors and MKT_vehicle_specs parameters | supplement_cost.csv | 281 + 33 |
| charging.json | CHG_charging_infrastructure, MKT_ev_registrations_fleet, selected CHG_swapping_params and BLR_delivery_operations rows; 56-object OSM list | supplement_charging.csv | 80 + 24 |
| adoption.json | IND_rider_survey_findings, IND_customer_wtp, IND_company_ev_pledges, selected MKT and BLR rows | supplement_adoption.csv | 153 + 17 |
| context.json | BLR_hourly_speed_profile, BLR_traffic_speeds, BLR_city_profile, BLR_delivery_operations, DEM_waiting | none | 467 |
| sim_params.json | CHG_charging_params, CHG_swapping_params, DEM_distribution_parameters, DEM_waiting, selected MKT_vehicle_specs and SIM_model_coefficients | none | 208 |
| sources.json | every source id used (repo registry or SUP-) | | 296 |

A record can appear in more than one dataset (for example swap parameters). Counts are per file.

## Excluded rows

- 6 rows with inventory status `hold - ...` that fall in the tables used (BLR_city_profile 0020, 0021, 0028, 0031, 0036; BLR_delivery_operations 0010).
- Any `annual_partner_km` row (Swiggy mileage conflict).
- Other tables (INT, POL, MKT_demand_patterns, SIM coefficients beyond energy use, BLR_road_safety, CHG_degradation, IND_reliability_metrics) are not used by this dashboard.

## Quality limits

- 72% of repo records are *pending* in the repo's own review (unverified badge). *Checked* means one cited value was confirmed.
- `year` is blank in one source row (CHG_efficiency); shown as `unknown`.
- Supplement rows are read from an opened page or PDF but are single-reader extractions; PDF text came from `pdftotext` and
  column alignment in tables was checked only where noted. Several supplement values (BESCOM counts, CEEW averages, PM E-DRIVE rates, Karnataka road tax) duplicate repo rows: they are re-reads for confirmation, not new evidence.
- Mixed geography and year: TCO rows come from different studies. The Bengaluru TCO in the supplement is for 4-wheelers.
- Derived rows (midpoints, divisions) carry a `derived` flag.
