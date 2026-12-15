# Gap list (Step 1A/1B)

Written 15 Dec 2026 after reading `reports/verification.md`, `docs/DATA_SCHEMAS.md`, `docs/parameter_gaps.csv`,
`reports/gaps_and_questionnaire.md` and the secondary tables. Counts are from the files.

## How verification and joins work in the repo

- **Status is not in the data tables.** `data/secondary/*.csv` carry only the 11 schema columns. Status lives in
  `docs/simulation_parameter_inventory.csv` (1,702 rows) in `claim_check`: `selected value checked, see limits` (553),
  `pending claim check` (1,141), `hold - ...` (8). `record_id` = file stem + 4-digit data-row number
  (`BLR_city_profile-0020`); `build_data.py` joins on it and stops if a row has no inventory entry.
  `evidence_class` (company disclosure, news, official...) overrides the CSV `value_type`; it is kept in each record.
- **Joins to the registry:** `source_id` -> `registry/source_registry.csv` (658 IDs). All source IDs used by the tables resolve.
- "Checked" means the cited value was found in a document, not that the whole study is sound. Pending rows are shown as
  *unverified*. Held rows (8) are excluded: BLR_city_profile 0020, 0021, 0028, 0031, 0036 and BLR_delivery_operations 0010 are in
  the tables used here; BLR_road_safety 0018, 0019 are not used.
- Swiggy annual-km rows (24 vs 1.24 billion km, MKT_demand_patterns) are excluded per verification.md; they are not in the chosen tables anyway.

## Per planned analysis: what the repo has, what it lacks

| Analysis | Repo has | Lacks / stale | Supplement added |
|---|---|---|---|
| **TCO per km by mode** | 72 TCO rows: Delhi 2021 (ICCT, 13), India 2020-2026 (CEEW, others), Hyderabad 2025 (11), two Karnataka 2024 rows, Telangana rural 2025, one Germany row | No Bengaluru 2W or 3W delivery TCO. Different years, lifetimes, discount rates and vehicle classes. Bengaluru/Karnataka rows are few | TERI Bengaluru organised-logistics TCO (**4-wheeler only**, 2020), TERI Surat 3W, ICCT 2026 blog (assumptions not stated), CEEW re-read. None is a Bengaluru 2W/3W delivery TCO |
| **Cost calculator inputs** | Petrol INR 111.68/L (Bengaluru, 15 Dec 2026); diesel; two CNG rows (99 and 88.95 INR/kg, conflicting); KERC station energy charge INR 4.50/kWh; BESCOM domestic INR 5.80/kWh; Bengaluru public charging medians (DC 19.99, AC 15.25 INR/kWh); BESCOM public average 7.3; swap prices; efficiency (Wh/km 20-30 for e-2W, km/L rows); vehicle prices (TVS iQube, Activa, Treo Zor...); loan rates; maintenance; rider earnings and expense shares | No current Bengaluru petrol/CNG distributor-page confirmation of CNG. No Bengaluru-specific delivery-rider fuel receipts. Purchase prices for petrol 3W goods missing; e-2W prices India-wide. Km/L for petrol delivery 2W is owner-reported | PM E-DRIVE gazette and guidelines (official): incentive 5,000/2,500 INR/kWh, 15% cap, e-2W/e-3W(L5) terminal date 31 Mar 2026 (already passed). Karnataka EV lifetime tax (news). CNG price not recorded (aggregator conflict) |
| **Payback / incentives** | PM E-DRIVE rows (TCO-031/032), Karnataka road-tax rows (TCO-034/035), vehicle prices | Central e-2W/e-3W incentive **ended 31 Mar 2026** per the gazette read; Karnataka goods-e-3W incentive unknown. Subsidy-free payback only for most cases | Gazette and guidelines read; Karnataka policy text NOT read (paywall/DNS) |
| **CO2 per km** | CEA grid factor FY2024-25 0.710 t/MWh (CHG-002); FY2025-26 0.675 (CHG-003, *pending*); petrol 2.27193 kg/L (CHG-076, 2015); lifecycle ICCT/other values | CEA vintage question open; CNG factor weak (CHG-045 unit unresolved); no delivered-electricity loss factor | none |
| **Charging gap** | Station counts: India 26,367-29,277; Karnataka 5,880-6,097; Bengaluru 4,000 / 800 / 4,400+ / 310 BESCOM (166 functional); Bengaluru public points 599 and 1,091; 56 OSM objects | Definitions differ (stations vs guns vs connectors vs points); dates 2023-2026 differ; no single Bengaluru count with a definition and date | Citizen Matters (secondary) repeats 800/4,400/310/870/166; PIB 12 May 2026: Karnataka 1,243 chargers approved (not installed). Deccan Herald pages 403 |
| **EV registrations / fleet** | India FY2025 e-2W 1.20 M, e-3W 0.70 M; Karnataka CY2024 177,646; Bengaluru district 100,150 (2024); Bengaluru e-2W 43,778 (c.2021-22) | No goods e-3W by city/year time series; no Vahan | BioEnergy Times Aug 2026: Bengaluru 13,389 EVs registered in the month, stock >4.9 lakh, e-2W ~3.8 lakh, goods e-3W 9,876 (stock). Vahan dashboard empty and discontinued |
| **Adoption and barriers** | IND rider survey rows (Flipkart n>6,000 intent 46%, barrier 26.6% affordability; IND-072 Bengaluru n=350), YouGov 50% (India 2024), company pledge/count rows with `value_type` separating targets from counts | Flipkart barrier ranking only partly in repo; IND-072 is a quota sample (cannot give prevalence); SMN sample size unknown | Flipkart page re-read (45% willing, 40-80 km/day, 90% spend INR 2,000-5,000/month); barrier images unreadable; SMN percentages (96% combined cities; sample not stated) |
| **Company pledges vs deployment** | 70 rows (Amazon 10,000 target vs counts, Eternal 63,435 monthly active EV partners Mar 2026, Swiggy share 10-12%, Flipkart) | Few Bengaluru-specific; denominators differ | Instamart 100% by 2030 (target), Blinkit ~80% EV in Gurugram (claim, not Bengaluru) |
| **Operating context** | Hourly TomTom speed/congestion profile (288 rows, checked); dark-store counts 629-1,347 (Mint/CLSA vs Rewalto, different platforms and dates); gig workers; dwell and wait (22.3 min, 3.5 h) | **No dark-store locations or growth time series** (only dated counts); no order timing; no delivery distance for Bengaluru beyond IND-072 | none |
| **Simulator parameters** | Battery kWh and Wh/km from vehicle specs; charger power and charge times; swap time, throughput claims; MDRP prep time stats (US, perturbed, 2018); IND-072 38 min/day charging/swapping | Everything in `sim_params.json -> missing`: order arrival rates, usable battery, loaded Wh/km, charger ports per store, charged-pack stock, observed swap service times, deadline distributions, net hourly earnings by vehicle | none possible from secondary data |

## Gaps that could not be filled from a reliable source (they become labelled user assumptions or are omitted)

1. Bengaluru delivery-vehicle TCO for 2W/3W (nothing found); only 4W TERI and non-Bengaluru comparators.
2. Karnataka goods e-3W incentives and road-tax status, and delivery-fleet provisions of the Clean Mobility Policy 2025-30 (policy text not read).
3. Bengaluru CNG retail price from a distributor page (aggregators conflict).
4. Flipkart barrier percentages (image-only on the page); SMN survey sample size.
5. Dark-store locations and growth over time.
6. Real-world Bengaluru loaded Wh/km, order arrival rates, charger/pack stock, swap queues (fieldwork items G-series in `docs/parameter_gaps.csv`).
7. Vahan counts (portal empty and discontinued; replacement dashboard not fetched).
8. Deccan Herald BEE/BESCOM counts (HTTP 403): only secondary relays.

## Known data issues the UI must flag

- Station counts disagree (definitions, dates).
- Rows flagged *derived* (midpoints, "our division") are calculations, not observations.
- Swiggy annual mileage: two incompatible readings, both excluded.
- CEA grid factor: FY2024-25 value recovered; FY2025-26 (CHG-003) pending.
- BLR-045/048 are lower bounds; BLR-041/042/044 apply to Karnataka.
- IND-072 sample deliberately oversamples EV riders: no adoption prevalence.
