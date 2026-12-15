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

## Scenario simulator (Step 4): equations and limits

Banner on the page: "Scenario model with literature parameters and user assumptions. Not calibrated to Bengaluru order data; results are illustrative."
Code: `public/js/calc.js` (break-even), `public/js/sim.js` (engine, pure, seeded), `public/js/sim-worker.js` (Web Worker), `public/js/sim-ui.js` (panel). Tests: `tests/calc.test.mjs`, `tests/sim.test.mjs`.

**Analytic (E2/E7).** Per-km running cost = energy + maintenance; energy = fuel price / km per unit (fossil) or Wh/km / 1000 / (1 - loss) x tariff (EV).
F = (EV price - incentive - fossil price) / horizon (INR per year); s = fossil INR/km - EV INR/km; D = working days per month x 12.
Break-even km per day = F / (D x s). No break-even if s <= 0 and F > 0; 0 if F <= 0. The heat map recomputes this over fuel price x tariff multipliers.
Limits: single list prices, no resale, financing, insurance, battery replacement or charging downtime; petrol 3W omitted (no purchase price or sourced fuel economy);
EV incentive default 0 because the PM E-DRIVE e-2W/L5 e-3W window ended 31 Mar 2026 (later extensions unchecked).

**Charging-queue simulation (E3/E5).** One dark-store zone; Poisson order arrivals (rate = riders x orders per rider-hour); one-way distance uniform 0.5-1.5 x mean;
order energy = 2 x d x Wh/km; FIFO dispatch to any idle rider whose charge stays above the reserve; riders below the reserve go to charge.
Plug-in: detour -> queue for P ports -> charge at port kW x efficiency -> return. Swap: detour -> queue for a bay and a charged pack -> swap time -> return; the depleted pack recharges in R slots.
Pack conservation (stock + vehicles + in swap + recharging + waiting = riders + spares) is asserted at every swap event; per-rider energy balance initial + added - consumed = final is tested.
Event queue ordered by (time, creation order); seeded mulberry32; common random numbers (order stream and starting charges are generated once per replication seed and given to both strategies).
Outputs: P50/P95 order-to-door time and wait for a port or pack, share of orders late or undelivered, utilisation, orders per rider-hour, net earnings per online hour (payout - energy cost).
Means over 30-200 replications, 95% Student-t intervals, paired difference plug minus swap.

Parameter provenance in the panel: sourced defaults carry record badges (BLR-014 hours and charge-point distance; MKT-046 battery and Wh/km; CHG-032 charger power; CHG-015 swap time; CHG-019 pods of six packs; CHG-020 swap fee; TCO-027 tariff; TCO-022 payout, derived midpoint; DEM-001 service times, USA).
User assumptions (tag "assumption"): riders per zone, order rate, delivery distance, speed, deadline, reserve, starting-charge band, charging efficiency, ports, bays, recharge slots and power, swap-station detour distance (reuses the survey distance), all demand shape choices.
Still missing for calibration: see `missing` in `public/data/sim_params.json` (order arrivals, usable battery and reserve, loaded Wh/km, charger and pack stock at sites, queue behaviour at sites, and others).
Not built: EV-share sweep (E1), skipped under the plan's priority order (data, dashboard, polish, simulator; sweep first to go).
Known simplifications: constant speed, flat demand, one vehicle model, no batching, no charger or pack failures, swap packs charged to full, no cost of rider time while charging beyond lost orders, vehicle purchase cost excluded from net earnings.
Default results should be read as a worked example of the mechanism (independent of Bengaluru calibration): a plug-in strategy with a few slow ports removes riders from service for hours, while a swap strategy with spare packs does not. The size of that gap depends entirely on the assumed order rate, port count and spare stock.
