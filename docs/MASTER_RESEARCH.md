# Bengaluru last-mile delivery electrification
Phase 1 studies whether two- and three-wheelers can meet delivery windows while reducing total costs and emissions. See [baseline audit](INITIAL_AUDIT.md).

ICCT Figure 4 (TCO-010) ranks point charging ahead of swapping in its Delhi delivery scenario. Compare separately in Bengaluru because downtime, subscription prices and charger access can change this ranking.

## What constrains a Bengaluru shift?

In a quota sample of 350 riders, mean travel was 98.9 km per day and mean work time 9.2 hours. EV riders reported roughly 38 minutes lost to charging or swapping (IND-072 Tables 3–4 and discussion, also BLR-014). Measure detours, queues and connected time separately. The [Bengaluru review](../reports/BLR.md) explains why the city speed profile needs rider calibration.

## Executive assessment

**Decision for Phase 1.** The evidence supports investigating high-utilization electric two-wheelers first. The strongest economic case is a predictable shift with inexpensive charging outside paid hours. The high-risk case is a rider paying a fixed lease while searching for a compatible pack during the dinner rush. Cargo three-wheelers need a separate comparison at the same payload and service level. The collected evidence does not identify a defensible citywide EV percentage, break-even distance or emissions saving.

**Problem and questions.** The project asks when replacing a petrol delivery vehicle preserves completed orders and rider take-home pay while reducing fleet costs and emissions. Does the answer change between meal delivery, grocery, quick commerce and parcel rounds? How often will the next feasible job exceed the available battery reserve? When does saved downtime justify a swap subscription? Which mix remains feasible under rain, congestion, battery ageing and changing energy prices?

**Evidence rule.** IDs throughout resolve in the [central source registry](../registry/source_registry.csv). Consult [parameter rows](simulation_parameter_inventory.csv) for original units, dates, evidence class, verification scope, locator and use. A checked value confirms what was reported within the stated boundary. It can still be unsuitable for calibration. Read the [verification report](../reports/verification.md) before extracting data.

## Literature survey and screening

This is a PRISMA-inspired scoping review combining recovered records, targeted retrieval and citation checking. It prioritizes 2018–2026 studies of Indian delivery, relevant field observations, public benchmarks and methods that address energy, time windows, ownership or charging. Earlier foundational work anchors routing, emissions and ageing methods. Generic passenger evidence is retained only where its methodological role is clear. Unrelated technology and unsupported projections receive no calibration weight.

The [search log](../literature/screening_log.csv) spans 224 search and verification entries. [Record decisions](../literature/record_screening.csv) complement the [matrix](../literature/review_matrix.csv). The original searches used several discovery services, including OpenAlex and Crossref. Later checks compared saved records to original studies, government texts, operator pages and archived tables. The [ORS reconstruction](../literature/ors_search_hits.csv) preserves 255 listed hits and links exact identifiers. Unlinked hits have unknown original disposition. Counts overlap across searches and include lookups. No valid global search denominator or dual-reviewer adjudication can be reconstructed.

Of 157 review rows, 11 repeat identifiers, leaving 146 works by exact DOI or fallback URL. The source classifications include 89 journal papers, eight conference papers, seven preprints, 15 government reports, four industry reports and 20 research-organization reports, plus three other items. Classification comes from the source records. Some entries have abstract evidence only. This larger inherited collection includes overlapping analyses and variable publication quality. Use the narrower studies below for decision-making. The [numbered bibliography](../literature/IEEE_references.md) links back to source IDs.

## Market and operating segments

[Bain, 2026](https://www.bain.com/insights/how-india-shops-online-2026) estimates 2025 Indian e-retail GMV at USD 65–66 billion, including quick commerce at USD 10–11 billion (MKT-024). Merchant value depends on basket size. Converting it to city orders requires local market coverage, basket values and delivery modes. Fiscal-year Redseer estimates (MKT-022–023) use different periods and assumptions. Preserve their series separately.

The [market tables](../data/secondary/MKT_market_size.csv) and [demand patterns](../data/secondary/MKT_demand_patterns.csv) distinguish stores from requests. Mint's August 2026 five-platform mapping counts 735 Bengaluru stores (BLR-035/MKT-037). The seven-app December snapshot includes JioMart and DMart and reports 1,347 (BLR-034/MKT-038). The difference cannot identify net store openings. Ask for active depot locations, service polygons and shared facilities before assigning spatial demand.

Meal delivery has variable readiness and rider arrival. Quick commerce has store picking and a tight local service area. Conventional grocery can use booked slots. Parcels allow planned tours, repeated building visits and returns. Separate dispatch mechanisms matter as much as distance. Swiggy reports nearly 32% more dinner than lunch orders in its 2025 recap (MKT-025). That ratio provides a directional check on peaks. It cannot identify an hourly arrival rate or the fraction of all orders at dinner.

## Vehicles, payload and usable range

|Evidence|Implication for Bengaluru|
|---|---|
|TVS lists 114 km IDC for the 2.3 kWh iQube (MKT-053/086). Autocar reports 76.4 km in Eco against a 75 km claim for an older 2.2 kWh variant (MKT-087).|Use a paired comparison only within the same variant. A universal downward adjustment would miss the sign of the older test. Neither measures courier range.|
|The [Mahindra launch](https://www.mahindra.com/news-room/press-release/en/mahindra-launches-new-treo-zor-electric-3-wheeler-cargo) specifies 550 kg payload and a starting Delhi price of INR 273,000 after subsidies in 2020 (MKT-085).|Use the payload for variant screening and request current local quotations. Verify body configuration, gross weight and volume.|
|Piaggio's Apé E-Xtra FX Max page lists 8.34 kWh and both 130 ± 5 km in the specification and 115 ± 5 km in the FAQ (MKT-063, [archived source](../data/raw/MKT/piaggio_review/ape.html)).|Keep both claims. Resolve model year, battery version and test load with the manufacturer. Exclude passenger e-rickshaw Wh per passenger-km from cargo comparisons.|

The [specifications](../data/secondary/MKT_vehicle_specs.csv), [technical inputs](../data/secondary/SIM_model_coefficients.csv) and [charging parameters](../data/secondary/CHG_charging_params.csv) cover multiple model years. Installed kWh divided by advertised km ignores protected capacity, reserve and charging loss. The same Heliyon study appears as MKT-071 and SIM-019 with conflicting descriptions of measured versus modelled consumption. Treat it as a drive-cycle study pending protocol confirmation. The route-level test requires matched meter readings, payload, speed and state of charge. Use a lower-tail range criterion that permits reaching a compatible station after a failed delivery.

## Routing and operations research

[Erdoğan and Miller-Hooks (2012)](https://doi.org/10.1016/j.tre.2011.08.001), ORS-001, establish the refuelling-location problem for alternative fuels. [Schneider, Stenger and Goeke (2014)](https://doi.org/10.1287/trsc.2013.0490), ORS-002, combine customer time windows with recharging. Their full-recharge benchmark makes it possible to isolate the cost of relaxing that assumption. Partial charging (ORS-003–004) changes both the feasible route set and the value of a short stop. [Montoya et al. (2017)](https://doi.org/10.1016/j.trb.2017.02.004), ORS-007/CHG-068, model nonlinear charging. When charging tapers, the last energy increment may cost more service time than a second stop.

Goeke and Schneider (ORS-005) separate vehicle technologies. Hiermann et al. (ORS-006) make fleet size and mix decisions endogenous. In Bengaluru, assign cargo eligibility before optimizing electric share. Otherwise a low-cost two-wheeler can incorrectly replace a loaded cargo tour. Time-dependent travel and uncertain energy use (ORS-028–031) call for reserve checks along each route. Dynamic meal assignment (DEM-006) also needs rolling releases and rejection logic.

Froger et al. (ORS-015) introduce limited simultaneous charging. ORS-016–018 distinguish forecast waiting from realized station access. ORS-019–020 link station location and swap options. SIM-015 adds the distinction between bays and replenishment. A model with fast swaps but unlimited charged stock will systematically miss inventory failures. The [experiment design](../reports/simulation_methods.md) links these decisions to finite resources and stochastic replay.

## Charging and battery swapping

The [OSM extract](../data/secondary/CHG_bengaluru_charging_stations.csv) has 56 objects in the bounding box on 15 December 2026, including 11 tagged for battery swapping. The [JSON](../data/secondary/CHG_bengaluru_charging_stations.json) matches all fields. © OpenStreetMap contributors, ODbL 1.0 (CHG-049). DAT-011 excludes one relation. A relation can represent features also present as nodes. Deduplicate physical sites only after checking geometry and operator identifiers. Missing tags do not demonstrate absence.

Check compatibility, access hours, power, charged stock, queues and reliability before using any site. The [swap dataset](../data/secondary/CHG_swapping_params.csv) contains inconsistent reported throughput. CHG-013's 110 Bengaluru stations and CHG-014's reported 100 exchanges per station per day imply 11,000 daily if they describe the same active population. The latter also reports 22,000 monthly across the network. Different windows, coverage or reporting errors remain plausible. Exclude the combined rate. Separate physical exchange from rider travel and waiting.

The [KERC order](../data/raw/TCO/kerc_2025_tariff_annex9/TariffOrder-2025Annexure-9.pdf) sets the LT-6(c)/HT station energy component at INR 4.50/kWh for FY2025–26 through FY2027–28. LT fixed charges are INR 70/kW/month and HT demand charges INR 200/kVA/month (CHG-004/TCO-027/POL-029). This is one schedule cited three times. A rider may pay rent, per-swap tiers or public charging margins. A Servotech specification gives converter efficiency above 90% (CHG-077). It cannot establish total wall-to-pack efficiency.

## Economics, industry and human factors

[ICCT's Delhi study](../data/raw/TCO/icct_2021_swap_vs_charging/cost-compare-india-ice-2ws-nov21.pdf), Figure 4 (TCO-010), models five-year full-time delivery at 115 km/day. Its INR/km figures are 2.38 petrol, 1.55 swapped Okinawa, 1.19 point-charged Ather and 1.00 point-charged Okinawa. Comparing the two Okinawa options better isolates the charging arrangement. In the study's higher-use ride-hailing case the ranking changes with the opportunity cost of charging. Recover local downtime before assuming either strategy dominates.

CEEW (TCO-009) reports national two-wheeler averages of INR 1.48/km electric and 2.46 petrol, and three-wheeler figures of 1.28 electric, 2.35 CNG, 2.69 diesel and 3.21 petrol. The two-wheeler duty cycle differs from full-time delivery. Cargo class, lifetime, loan term and tax basis must match. The [price inputs](../data/secondary/TCO_cost_inputs.csv) include Bengaluru petrol at INR 111.68/L on 15 December 2026 (TCO-029, [saved city table](../data/raw/TCO/petrol_review/mint.html)). Treat that as a dated news observation and use receipts to validate actual expenditure.

The [Bengaluru quota study](https://www.aijfr.com/papers/2026/5/8083.pdf#page=1), IND-072, reports these monthly means in Table 4. The sample deliberately oversampled EVs at pickup hubs. Fuel or charging plus maintenance is calculated from the component rows.

|Rider group|Sample|Energy + maintenance, INR|Reported net earnings, INR|
|---|---:|---:|---:|
|Petrol|134|9,080|17,446|
|Owned EV|100|2,029|24,743|
|Leased EV|116|1,826|21,966|

The leased group has the lowest combined energy and maintenance outlay but pays INR 5,066 monthly rent. Owned-EV respondents report INR 3,069 in monthly instalments. Gross earnings also differ. Ownership selection, route allocation and time online confound a causal interpretation. Measure net hourly earnings and downside risk alongside [published TCO](../data/secondary/TCO_published_results.csv). Reconcile instalments with asset ownership when comparing economic costs.

[Amazon India](https://www.aboutamazon.in/news/sustainability/amazon-has-10000-electric-vehicles-milestone) reported surpassing its 10,000 EV target in October 2024 (IND-001). The [industry table](../data/secondary/IND_company_ev_pledges.csv) separates fleet counts, pledges and package shares. Flipkart's transition pledge and reported fleet milestones use different denominators (IND-009/012). A national count cannot give the fraction of Bengaluru orders delivered electrically. Mint reports over 25% of Bengaluru online food deliveries by EV in 2025 (BLR-045), with platform coverage unclear. Retain the lower-bound language.

[YouGov](https://yougov.com/articles/49708-are-consumers-ready-to-pay-more-for-eco-friendly-delivery) reports 50% willingness among Indian respondents to pay more for sustainable delivery (IND-055). It does not specify an EV fee accepted at checkout. Compare actual price, promised time, delay tolerance and opt-out. Use the [customer table](../data/secondary/IND_customer_wtp.csv), [rider findings](../data/secondary/IND_rider_survey_findings.csv) and [reliability metrics](../data/secondary/IND_reliability_metrics.csv) with their distinct samples and promise definitions.

## Environmental boundaries

For a generation-side sensitivity use the [CEA FY2024–25 weighted average](https://cea.nic.in/api/cdm-report-version/view-pdf/hi/78#page=27) of 0.710 t CO₂/MWh, equivalent to 710 g CO₂/kWh (CHG-002). This national average differs from a marginal generator and from delivered electricity. The inherited later vintage CHG-003 is pending recheck. [India GHG Program](https://indiaghgp.org/sites/default/files/Road%20Transport%20Technical%20Paper.pdf) gives 2.27193 kg CO₂/L motor gasoline (CHG-076, 2015 consultation). Check ethanol blend and avoid using the historic factor as a current fuel-cycle value.

[ICCT Table 1](../data/raw/CHG/icct_review/2w.pdf) estimates 60.9 versus 37.5 g CO₂e/km for gasoline and electric scooters registered in 2021, respectively, with 38.4% reported savings (CHG-041). This comparison includes vehicle production and uses a modelled lifetime mix. The footnote prints a questionable petrol intensity unit. The rounded electric components sum to 37.6. Keep the reported total and avoid reconstructing the model from those rounded entries. Recalculate with measured electricity, battery replacement and total lifetime km before extrapolating to commercial delivery. See [factors](../data/secondary/CHG_emission_factors.csv) and [degradation evidence](../data/secondary/CHG_degradation.csv).

## Government policy

The [policy review and timeline](../reports/POL.md) explains the transition from FAME II through EMPS and PM E-DRIVE. Scheme duration, claim deadline and eligibility differ. The August amendment records closure of registered L5 support on 26 December 2025 (POL-001 §5). Do not apply a generic EV grant. Karnataka encourages clean delivery fleets by 2030 (POL-021 §4.1.2). Delhi's notified fleet milestones apply to its own covered providers (POL-036/040). Use Delhi only as a policy counterfactual. Recheck amendments, taxes and actual invoice support at purchase. [Policy records](../data/secondary/POL_policy_parameters.csv) preserve schedule dates and clauses.

## Bengaluru and comparative evidence

The central 2025 weekday profile falls from 28.0 km/h at midnight to 13.3 at 18:00 (BLR-001). At 18:00 the wider metro average is 15.0. These are means from probe traffic. Applying congestion again would duplicate delays. Use the [hourly series](../data/secondary/BLR_hourly_speed_profile.csv) with the [climate normals](../data/secondary/BLR_climate.csv) as contextual strata. A city normal of 1,077.6 mm/year (BLR-029) cannot identify rain during any shift. [Local evidence](../reports/BLR.md) also separates registration stocks, crash counts and geography. No citywide crash count identifies delivery-specific risk.

|Comparison|Transferable design|Limit on transfer|
|---|---|---|
|Changsha, China (INT-016, [Fig. 4](https://www.mdpi.com/2071-1050/15/23/16227))|Mean daily riding of 65.4 km versus 99.3 at the 85th percentile illustrates why tail demand matters.|One e-bike station and season. Estimate the local upper tail independently.|
|Taiwan (INT-022–025, 031)|Separate cabinets, sites, subscribers, charged packs and per-day exchanges. Compare peak incentives.|Operator claims use different dates and definitions. Hardware compatibility and market density differ.|
|Surabaya and wider Southeast Asia (INT-045, 032–033)|Track income and jobs before and after a change in pack capacity. Separate courier work from ride-hailing.|Single-rider evidence cannot set expected earnings. National rules and operating speeds differ.|
|Kenya and Rwanda (INT-048–051)|Compare battery service, asset finance and sensitivity to grid mix.|Motorcycle taxis have different loads, fares and daily distances. Imported break-even periods are unsuitable.|
|Berlin, Munich and London (SIM-010–011, INT-060)|Validate network assignment and compare consolidation and cargo access.|Vehicle sizes, street access and carrier organization differ.|

Use the [comparative metrics](../data/secondary/INT_comparative_metrics.csv) as external checks only.

## Demand, datasets and simulation

The [NCAER report](../data/raw/MKT/ncaer_review/workers.pdf), PDF p.68 (MKT-018), reports 94.9 km/day for active workers, 118 for long shifts and 59 for short shifts. Its 12.1 km work radius differs from order distance. The [Dvara diaries](https://dvararesearch.com/wp-content/uploads/2023/12/Research-Report_-The-financial-lives-of-platform-workers-A-diaries-study-in-Bengaluru-India.pdf#page=56) give 12.8 working hours and 3.5 waiting hours in the food and grocery segment (BLR-053 A3.6). Ask separately about online, productive and idle time to interpret the difference from IND-072.

[FoodMatch](https://arxiv.org/pdf/2008.12905), Table II (DEM-006), gives preparation figures of 8.45 and 9.34 for anonymized cities A and B. Minutes are inferred. The ten US MDRP base instances yield 17.65 minutes mean, 15 median and 30 at P90 across 15,701 orders (DEM-002). Preparation begins before rider arrival in many cases. Summing full preparation and travel would inflate delivery time. Use the [distribution table](../data/secondary/DEM_distribution_parameters.csv) to compare candidate families. Test empirical tails, service clocks and conditional arrival rates against local logs.

The [dataset review](../reports/DAT.md) and [17-entry catalogue](../reports/DAT_catalogue.csv) retain 16 candidates and reserve Open Charge Map pending access. Start with Solomon and Schneider benchmarks, use overseas traces for event logic and OSM for local routing. Licence and redistributability differ. The [methods report](../reports/simulation_methods.md) specifies queueing, state of charge, network tools, validation and experiments E1–E10. Compare fleet share, parity distance, charger capacity, battery size, swapping, peaks, prices, ageing, congestion and joint fleet choice using common demand. No experiments have been run.

## Evidence gaps and next decision

The [gap analysis and questionnaire requirements](../reports/gaps_and_questionnaire.md) identifies why the existing studies cannot jointly predict local service, costs and emissions. The [33 missing inputs](parameter_gaps.csv) distinguish rider, customer and operator recall from instrumented measurements and official data. Of 1,702 inventory rows, 553 have selected value checks, 1,141 remain provisional and eight are on hold. These totals include repeated evidence and 288 hourly profile entries. They do not count independent studies. Fieldwork should prioritize matched shifts, charger access, active pack stock, metered energy, order timestamps, net earnings and 3W payload.

Consult [progress and completion summary](RESEARCH_PROGRESS.md), [changelog](RESEARCH_CHANGELOG.md) and [initial audit](INITIAL_AUDIT.md). Phase 1 supplies a research baseline with documented exceptions. No form, synthetic response, simulation, optimization service or dashboard has been created.

For collaborators, the [handoff prompt](../HANDOFF.md) explains how to trace evidence in the shared checkout.
