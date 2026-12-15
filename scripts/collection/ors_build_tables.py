"""ORS track: build registry/sources_ORS.csv and literature/matrix_ORS.csv from curated records.
Content was extracted manually from verified sources (see verification column). Run: python3 -I ors_build_tables.py <base_dir>"""
import csv, sys, os
base = sys.argv[1]
ACC = "2026-12-15"
CR = "DOI resolved via Crossref API (api.crossref.org/works) - metadata matched; OpenAlex record checked"
P = []  # each: dict with registry + matrix fields; matrix=None for support-only sources
def add(**k): P.append(k)

add(id="ORS-001", st="peer_reviewed_paper", title="A Green Vehicle Routing Problem", au="Erdoğan, Sevgi; Miller-Hooks, Elise",
 venue="Transportation Research Part E: Logistics and Transportation Review 48(1):100-114", date="2012-01", year="2012", doi="10.1016/j.tre.2011.08.001",
 geo="Global", topics="G-VRP; alternative-fuel vehicles; refuelling stations; foundational", units="n/a", rel="high", reln="Seminal peer-reviewed paper (OpenAlex 1,423 citations); content taken from secondary description in Keskin & Catay working paper, full text not read",
 ver=CR+"; content via Keskin & Catay (2016) WP full text (ORS-004)",
 mx=dict(stype="optimisation_model", veh="alternative-fuel vehicles (generic)", meth="MILP for the Green VRP: minimise distance with route-length limit and refuelling at alternative fuel stations (AFS); fixed refuelling time, full refuel; Modified Clarke-Wright Savings and Density-Based Clustering heuristics.",
 data="40 small instances (20 customers) and 12 instances up to 500 customers (as described by Keskin & Catay 2016)", q="Benchmark-setting paper; no cost/emission savings figures retrieved.",
 lim="No time windows, no load capacity, constant refuelling time, full refuelling, linear fuel use per distance.", gaps="Opened EV-specific extensions: partial/nonlinear recharging, time windows, capacity.", sim="mixed_fleet; charging_queueing"))

add(id="ORS-002", st="peer_reviewed_paper", title="The Electric Vehicle-Routing Problem with Time Windows and Recharging Stations", au="Schneider, Michael; Stenger, Andreas; Goeke, Dominik",
 venue="Transportation Science 48(4):500-520", date="2014-11", year="2014", doi="10.1287/trsc.2013.0490", geo="Global", topics="EVRPTW; recharging stations; VNS/TS; benchmark instances; foundational", units="abstract units (distance, energy, time)",
 rel="high", reln="Seminal peer-reviewed paper (OpenAlex 1,629 citations); abstract plus instance files read", ver=CR+"; abstract read via OpenAlex; benchmark instance files read (ORS-052)",
 mx=dict(stype="optimisation_model", veh="generic EV (electric commercial vehicle)", meth="Introduces E-VRPTW with load capacity, customer time windows and en-route recharging (full recharge, linear in time); hybrid Variable Neighbourhood Search + Tabu Search.",
 data="56 instances of 100 customers + 21 stations built from Solomon VRPTW; 36 small instances (5/10/15 customers)", q="Instance parameters (c101_21): battery Q=79.69, load C=200, consumption r=1.0 per distance unit, inverse recharging rate g=3.39, speed v=1.0 (abstract units); battery sized as max(charge for 60% of avg BKS VRPTW route length, 2x longest customer-station arc) per Kucukoglu et al. 2021.",
 lim="Full recharge only; linear charging; constant energy per distance; unlimited station capacity; deterministic.", gaps="Partial and nonlinear charging, station capacity, load-dependent energy (addressed by ORS-004, 005, 007, 015).",
 sim="charging_queueing; fleet_penetration"))

add(id="ORS-003", st="peer_reviewed_paper", title="A heuristic approach for the green vehicle routing problem with multiple technologies and partial recharges", au="Felipe, Ángel; Ortuño, M. Teresa; Righini, Giovanni; Tirado, Gregorio",
 venue="Transportation Research Part E: Logistics and Transportation Review 71:111-128", date="2014-11", year="2014", doi="10.1016/j.tre.2014.09.003", geo="Global", topics="G-VRP; partial recharging; multiple charger technologies; simulated annealing", units="n/a",
 rel="high", reln="Peer-reviewed; content via secondary description only (Keskin & Catay WP)", ver=CR+"; content via Keskin & Catay (2016) WP (ORS-004)",
 mx=dict(stype="optimisation_model", veh="generic EV", meth="Extends G-VRP to EVs with partial recharges and multiple recharging technologies (power levels); constructive + local search heuristics and simulated annealing.",
 data="Randomly generated instances and Erdogan & Miller-Hooks GVRP data", q="Reported qualitatively that partial recharge and multiple technologies give cost/energy savings and restore feasibility in some instances (per ORS-004); exact figures not retrieved.",
 lim="No time windows; linear charging per technology.", gaps="Charger-technology choice under nonlinear curves (later ORS-007).", sim="charging_queueing; swap_vs_plugin"))

add(id="ORS-004", st="peer_reviewed_paper", title="Partial recharge strategies for the electric vehicle routing problem with time windows", au="Keskin, Merve; Çatay, Bülent",
 venue="Transportation Research Part C: Emerging Technologies 65:111-127", date="2016-04", year="2016", doi="10.1016/j.trc.2016.01.013", geo="Global", topics="EVRPTW-PR; partial recharging; ALNS", units="% distance deviation",
 rel="high", reln="Peer-reviewed; author working paper (pre-publication version) read in full - numbers may differ slightly from final version", ver=CR+"; full text of author working paper read (research.sabanciuniv.edu eprint 26033)",
 url="https://research.sabanciuniv.edu/id/eprint/26033/1/WP_EVRPTW-Partial_Recharge_KeskinCatay.pdf",
 mx=dict(stype="optimisation_model", veh="generic EV", meth="0-1 MILP for EVRPTW with partial recharging; Adaptive Large Neighbourhood Search with station removal/insertion operators; tests free recharge quantity vs fixed fractions q=0.3/0.4/0.5.",
 data="Schneider et al. (2014) E-VRPTW instances (100 customers, 21 stations); 25,000 ALNS iterations", q="Avg total-distance change vs full charging: -1.67% (free recharge amount), -0.81% (q=0.3), -0.92% (q=0.4), -0.73% (q=0.5); up to -7.31% on c104; one fewer vehicle in some type-1 instances; 4 new best-known EVRPTW solutions.",
 lim="Linear charging; constant consumption; unlimited charger capacity; deterministic.", gaps="Benefit largest with tight time windows; nonlinear charging not modelled.", sim="charging_queueing; swap_vs_plugin"))

add(id="ORS-005", st="peer_reviewed_paper", title="Routing a mixed fleet of electric and conventional vehicles", au="Goeke, Dominik; Schneider, Michael",
 venue="European Journal of Operational Research 245(1):81-99", date="2015-08", year="2015", doi="10.1016/j.ejor.2015.01.049", geo="Global", topics="mixed fleet; E-VRPTWMF; load-dependent energy; longitudinal dynamics; ALNS", units="% cost gap; count of infeasible instances",
 rel="high", reln="Peer-reviewed; abstract via RePEc; numerical results taken from first author's doctoral dissertation chapter reproducing the paper (ORS-050)", ver=CR+"; abstract read on RePEc/IDEAS; results read in Goeke (2018) dissertation",
 mx=dict(stype="optimisation_model", veh="electric commercial vehicle; ICE commercial vehicle", meth="E-VRPTW with mixed fleet; energy from longitudinal dynamics P_M = (m a + 0.5 c_d rho A v^2 + m g sin(alpha) + c_r m g cos(alpha)) v with mass = curb + cargo, regression-based motor/battery efficiency; diesel via Demir et al. fuel model; ALNS + local search.",
 data="New E-VRPTWMF instances; VRPTW and E-VRPTW benchmarks", q="Planning with full-load estimate: solutions feasible but 1.89% avg cost gap and >5% cost overestimation; half-load estimate: 17 of 45 instances infeasible (stranded EVs / time-window violations), ~1% gap, costs underestimated by 0.94%; EVs share of distance rises when objective excludes battery cost and falls when battery depreciation included.",
 lim="Constant speed per arc, no acceleration; no temperature/auxiliary load; unlimited stations; deterministic.", gaps="Energy model with real speed profiles (ORS-023), temperature (ORS-024).", sim="mixed_fleet; fleet_penetration; cost_emissions_per_delivery"))

add(id="ORS-006", st="peer_reviewed_paper", title="The Electric Fleet Size and Mix Vehicle Routing Problem with Time Windows and Recharging Stations", au="Hiermann, Gerhard; Puchinger, Jakob; Ropke, Stefan; Hartl, Richard F.",
 venue="European Journal of Operational Research 252(3):995-1018", date="2016-08", year="2016", doi="10.1016/j.ejor.2016.01.038", geo="Global", topics="fleet size and mix; heterogeneous EV fleet; branch-and-price; ALNS", units="% deviation from best-known solution",
 rel="high", reln="Peer-reviewed; accepted manuscript read in full (DTU Orbit)", ver=CR+"; full text accepted manuscript read (backend.orbit.dtu.dk)", url="https://backend.orbit.dtu.dk/ws/files/128525261/The_Electric_Fleet_Size.pdf",
 mx=dict(stype="optimisation_model", veh="heterogeneous EV types (3-6 types differing in capacity, battery, acquisition cost)", meth="E-FSMFTW: choose fleet composition and routes; branch-and-price (exact, small) and ALNS with labelling for station insertion (large).",
 data="168 instances from Schneider et al. E-VRPTW + Liu & Shen (1999) vehicle classes A/B/C; battery scaled Y_k=(1+(s*k/|V|)-s/2)*Y, s=0.1|V|", q="Using the full vehicle mix: 0.60-1.25% avg deviation from BKS; restricting to a single vehicle type: 5.28%-117.14% avg deviation; BKS routes use <1 station visit per route on average (max ~2).",
 lim="Consumption and charging rates identical across types (authors note this is unrealistic); linear charging; no ICE vehicles in main set.", gaps="Realistic type-specific energy/charging data; mixed ICE-EV and 2W/3W classes.", sim="mixed_fleet; fleet_penetration"))

add(id="ORS-007", st="peer_reviewed_paper", title="The electric vehicle routing problem with nonlinear charging function", au="Montoya, Alejandro; Guéret, Christelle; Mendoza, Jorge E.; Villegas, Juan G.",
 venue="Transportation Research Part B: Methodological 103:87-110", date="2017-09", year="2017", doi="10.1016/j.trb.2017.02.004", geo="Global", topics="E-VRP-NL; nonlinear charging; piecewise linear charging curves; benchmark instances", units="kWh; h; kWh/km; km/h; %",
 rel="high", reln="Peer-reviewed; HAL preprint text read via Exa index (HAL direct fetch blocked) and public instance files read", ver=CR+"; preprint text read (hal-01331293v3) via Exa; VRP-REP instance XML parsed (ORS-051)",
 mx=dict(stype="optimisation_model", veh="Peugeot iOn (small EV)", meth="E-VRP with partial charging and piecewise-linear concave charging functions per station type (11/22/44 kW) fitted to measured data; hybrid metaheuristic (ILS + set partitioning).",
 data="120 new instances: 10-320 customers in 120x120 km semi-urban area, low/high charger availability, random or p-median station siting", q="Battery 16 kWh, 0.125 kWh/km, 40 km/h, Tmax 10 h; PWL fit errors 0.90%/1.24%/1.90% for 11/22/44 kW; time to 13.6/15.2/16 kWh = 1.26/1.54/2.04 h (slow), 0.62/0.77/1.01 h (moderate), 0.31/0.39/0.51 h (fast); neglecting nonlinear charging may yield infeasible or overly expensive solutions (abstract-level claim).",
 lim="Consumption still linear in distance; unlimited station capacity; deterministic.", gaps="Station capacity (ORS-015) and battery degradation not modelled.", sim="charging_queueing; battery_degradation; swap_vs_plugin"))

add(id="ORS-008", st="peer_reviewed_paper", title="50th Anniversary Invited Article—Goods Distribution with Electric Vehicles: Review and Research Perspectives", au="Pelletier, Samuel; Jabali, Ola; Laporte, Gilbert",
 venue="Transportation Science 50(1):3-22", date="2016-02", year="2016", doi="10.1287/trsc.2015.0646", geo="Global", topics="review; electric freight; research agenda", units="n/a",
 rel="high", reln="Invited peer-reviewed review; abstract only", ver=CR+"; abstract read",
 mx=dict(stype="review", veh="electric freight vehicles", meth="Survey of technological/market background and OR research on goods distribution with EVs; research perspectives.", data="Literature to 2015", q="No numeric synthesis retrieved.",
 lim="Pre-2016 coverage; abstract-level reading only.", gaps="States EV goods distribution received less attention than passenger EVs.", sim="fleet_penetration; charging_queueing"))

add(id="ORS-009", st="peer_reviewed_paper", title="A Survey on the Electric Vehicle Routing Problem: Variants and Solution Approaches", au="Erdelić, Tomislav; Carić, Tonči",
 venue="Journal of Advanced Transportation 2019:5075671", date="2019-05-09", year="2019", doi="10.1155/2019/5075671", geo="Global", topics="review; E-VRP variants; energy consumption models; metaheuristics", units="n/a",
 rel="high", reln="Open-access peer-reviewed survey; abstract read", ver=CR+"; abstract read",
 mx=dict(stype="review", veh="generic EV", meth="Review of E-VRP variants, EV characteristics, energy consumption models and (meta)heuristics.", data="Literature to ~2018", q="No numeric synthesis retrieved.",
 lim="Abstract-level reading.", gaps="Energy model realism and adapted heuristics flagged.", sim="mixed_fleet; charging_queueing"))

add(id="ORS-010", st="peer_reviewed_paper", title="The electric vehicle routing problem and its variations: A literature review", au="Kucukoglu, Ilker; Dewil, Reginald; Cattrysse, Dirk",
 venue="Computers & Industrial Engineering 161:107650", date="2021-11", year="2021", doi="10.1016/j.cie.2021.107650", geo="Global", topics="review; EVRP taxonomy; energy models; charging policies; benchmarks", units="count of papers; %",
 rel="high", reln="Peer-reviewed; accepted manuscript read in full (KU Leuven Lirias)", ver=CR+"; full text accepted manuscript read (lirias.kuleuven.be)",
 url="https://lirias.kuleuven.be/retrieve/1c852e92-a931-4287-be35-695a3a9f67ad",
 mx=dict(stype="review", veh="generic EV", meth="Structured review of 136 publications classified by objective, energy-consumption function (linear by distance/speed/load/gradient/time, nonlinear, stochastic), charging policy, fleet, solution method; benchmark comparison.", data="136 papers; Schneider et al. benchmark results compiled",
 q="Only 16 of 136 papers consider heterogeneous fleets; 'in almost all works' energy uses constant per-distance rate; charging usually constant rate; Keskin & Catay partial charging distance savings 'up to 1.64%' on average.",
 lim="Coverage to ~2020; little on 2W/3W or developing countries.", gaps="Realistic energy (traffic, weather, load, regen, HVAC); battery safety buffer; mixed ICE/EV fleets; low-emission-zone instances; nonlinear charging; cost-based objectives.", sim="mixed_fleet; congestion; charging_queueing; battery_degradation"))

add(id="ORS-011", st="peer_reviewed_paper", title="Green vehicle routing problem: A state-of-the-art review", au="Asghari, Mohammad; Mirzapour Al-e-hashem, S. Mohammad J.",
 venue="International Journal of Production Economics 231:107899", date="2021-01", year="2021", doi="10.1016/j.ijpe.2020.107899", geo="Global", topics="review; green VRP; ICEV; AFV; HEV", units="n/a",
 rel="high", reln="Peer-reviewed review; abstract read", ver=CR+"; abstract read via Semantic Scholar",
 mx=dict(stype="review", veh="ICE; AFV; hybrid; EV", meth="Systematic review and classification of Green-VRP into ICEV, AFV and HEV streams with formulation/solution summaries.", data="Literature to ~2020", q="No numeric synthesis retrieved.",
 lim="Abstract-level reading.", gaps="Identifies literature gaps per variant (details not retrieved).", sim="mixed_fleet; cost_emissions_per_delivery"))

add(id="ORS-012", st="peer_reviewed_paper", title="Battery Management in Electric Vehicle Routing Problems: A Review", au="Martin, Xabier A.; Escoto, Marc; Guerrero, Antoni; Juan, Angel A.",
 venue="Energies 17(5):1141", date="2024-02-28", year="2024", doi="10.3390/en17051141", geo="Global", topics="review; battery management; uncertainty; V2G", units="n/a",
 rel="medium", reln="Open-access MDPI review; abstract read", ver=CR+"; abstract read",
 mx=dict(stype="review", veh="generic EV", meth="Review of battery-management approaches in EV routing, team orienteering and arc routing problems.", data="Literature to 2023", q="Key finding (abstract): shift toward handling uncertainty, dynamic conditions and synchronisation in large-scale EV routing.",
 lim="Abstract-level reading.", gaps="Battery-aware dynamic routing at scale.", sim="battery_degradation; reliability"))

add(id="ORS-013", st="peer_reviewed_paper", title="Electric Vehicles in Last-Mile Delivery: A Bibliometric Review", au="Mogire, Eric; Kilbourn, Peter; Luke, Rose",
 venue="World Electric Vehicle Journal 16(1):52", date="2025-01-20", year="2025", doi="10.3390/wevj16010052", geo="Global", topics="review; bibliometric; last-mile; developing economies", units="count of publications",
 rel="medium", reln="Open-access bibliometric review (Scopus); abstract read", ver=CR+"; abstract read",
 mx=dict(stype="review", veh="EV; e-micromobility", meth="Bibliometric analysis of 375 Scopus publications on EVs in last-mile delivery.", data="375 Scopus records", q="USA among pioneering countries; micro-mobility theme growing; emerging technologies underexplored especially in developing economies.",
 lim="Bibliometric (no content synthesis of models).", gaps="Charging infrastructure optimisation, e-micromobility, developing-economy studies.", sim="fleet_penetration"))

add(id="ORS-014", st="peer_reviewed_paper", title="Improved formulations and algorithmic components for the electric vehicle routing problem with nonlinear charging functions", au="Froger, Aurélien; Mendoza, Jorge E.; Jabali, Ola; Laporte, Gilbert",
 venue="Computers & Operations Research 104:256-294", date="2019-04", year="2019", doi="10.1016/j.cor.2018.12.013", geo="Global", topics="E-VRP-NL; formulations; labelling", units="n/a",
 rel="high", reln="Peer-reviewed; author post-print passages read via Exa index", ver=CR+"; author post-print passages read (math.u-bordeaux.fr)",
 mx=dict(stype="optimisation_model", veh="generic EV", meth="New arc- and path-based formulations for E-VRP-NL and improved charging-decision components for metaheuristics; objective minimises total time (driving+service+charging).",
 data="20 ten-customer and 20 twenty-customer Montoya et al. instances", q="Numeric gains not retrieved.", lim="Instances keep linear consumption per distance.", gaps="Capacitated stations (addressed in ORS-015).", sim="charging_queueing"))

add(id="ORS-015", st="peer_reviewed_paper", title="The Electric Vehicle Routing Problem with Capacitated Charging Stations", au="Froger, Aurélien; Jabali, Ola; Mendoza, Jorge E.; Laporte, Gilbert",
 venue="Transportation Science 56(2):460-482", date="2022-03", year="2022", doi="10.1287/trsc.2021.1111", geo="Global", topics="charger capacity; nonlinear charging; branch-and-cut; route pool", units="n/a",
 rel="high", reln="Peer-reviewed; abstract read", ver=CR+"; abstract read via OpenAlex",
 mx=dict(stype="optimisation_model", veh="generic EV", meth="E-VRP-NL-C: nonlinear charging, multiple technologies, en-route charging, explicit number of chargers at private stations; continuous-time model; ILS route generator + branch-and-cut assembler.",
 data="Instance set derived from E-VRP-NL literature", q="States much E-VRP research implicitly assumes unlimited simultaneous charging; four assembly strategies compared (numbers not retrieved).",
 lim="Private stations only; deterministic.", gaps="Public stations with stochastic queues (ORS-017, ORS-018).", sim="charging_queueing"))

add(id="ORS-016", st="peer_reviewed_paper", title="Electric Vehicle Routing Problem with Time-Dependent Waiting Times at Recharging Stations", au="Keskin, Merve; Laporte, Gilbert; Çatay, Bülent",
 venue="Computers & Operations Research 107:77-94", date="2019-07", year="2019", doi="10.1016/j.cor.2019.02.014", geo="Global", topics="queueing at chargers; time-dependent waiting; matheuristic", units="% total cost",
 rel="high", reln="Peer-reviewed; abstract read", ver=CR+"; abstract read via Semantic Scholar",
 mx=dict(stype="optimisation_model", veh="generic EV", meth="EVRPTW with time-dependent queueing times at capacity-limited stations, soft time windows; MILP (CPLEX) and ALNS+MILP matheuristic.",
 data="Instances derived from EVRPTW benchmarks", q="Waiting at stations increases total cost by 1%-26% depending on problem type and queue length; recharges shift to less crowded mid-day hours.",
 lim="Waiting-time profiles exogenous/deterministic.", gaps="Stochastic waits (ORS-017).", sim="charging_queueing; peak_demand"))

add(id="ORS-017", st="peer_reviewed_paper", title="A simulation-based heuristic for the electric vehicle routing problem with time windows and stochastic waiting times at recharging stations", au="Keskin, Merve; Çatay, Bülent; Laporte, Gilbert",
 venue="Computers & Operations Research 125:105060", date="2021-01", year="2021", doi="10.1016/j.cor.2020.105060", geo="Global", topics="stochastic queueing; simulation-optimisation; ALNS", units="n/a",
 rel="high", reln="Peer-reviewed; abstract read", ver=CR+"; abstract read via Semantic Scholar",
 mx=dict(stype="simulation", veh="generic EV", meth="Two-stage simulation-based ALNS: plan with expected waits, then simulate realised queues and penalise time-window violations/late depot returns.",
 data="EVRPTW-derived instances", q="Uncertainty in waiting times 'may have significant impact on route plans' (no figure retrieved).", lim="Queue distributions assumed.", gaps="Real charger occupancy data.", sim="charging_queueing; reliability"))

add(id="ORS-018", st="peer_reviewed_paper", title="Electric Vehicle Routing with Public Charging Stations", au="Kullman, Nicholas D.; Goodson, Justin C.; Mendoza, Jorge E.",
 venue="Transportation Science 55(3):637-659", date="2021-05", year="2021", doi="10.1287/trsc.2020.1018", geo="Global", topics="public charging; queue dynamics; dynamic routing; rollout", units="% of dual bound",
 rel="high", reln="Peer-reviewed; abstract read", ver=CR+"; abstract read via OpenAlex",
 mx=dict(stype="optimisation_model", veh="electric commercial vehicle", meth="EVRP with public-private recharging; MDP with anticipatory routing policies (static, rollout) responding to observed public-station queues; dual bounds via decomposition.",
 data="Real industry instances", q="Policies within 10% of a dual bound; significantly outperform depot-only charging (industry standard).", lim="Single-vehicle-style decomposition; queue model assumptions.", gaps="Fleet-level interaction at public stations.", sim="charging_queueing; reliability"))

add(id="ORS-019", st="peer_reviewed_paper", title="Solving the battery swap station location-routing problem with capacitated electric vehicles using an AVNS algorithm for vehicle-routing problems with intermediate stops", au="Hof, Julian; Schneider, Michael; Goeke, Dominik",
 venue="Transportation Research Part B: Methodological 97:102-112", date="2017-03", year="2017", doi="10.1016/j.trb.2016.11.009", geo="Global", topics="battery swap station; location-routing; AVNS", units="n/a",
 rel="high", reln="Peer-reviewed; TLDR/abstract-level only", ver=CR+"; Semantic Scholar TLDR read",
 mx=dict(stype="optimisation_model", veh="generic EV (capacitated)", meth="Extends an Adaptive VNS for VRPs with intermediate stops to the battery swap station location-routing problem (BSS-EV-LRP).",
 data="Literature BSS-LRP instances", q="Not retrieved.", lim="Swaps treated as instantaneous full replenishment; station inventory not modelled (per problem class).", gaps="Battery inventory at swap stations.", sim="swap_vs_plugin"))

add(id="ORS-020", st="peer_reviewed_paper", title="Electric vehicle routing problem with time windows, recharging stations and battery swapping stations", au="Verma, Amit",
 venue="EURO Journal on Transportation and Logistics 7(4):415-451", date="2018-12", year="2018", doi="10.1007/s13676-018-0136-9", geo="Global", topics="battery swapping; recharging; EVRPTW", units="n/a",
 rel="high", reln="Peer-reviewed; abstract read", ver=CR+"; abstract read via OpenAlex",
 mx=dict(stype="optimisation_model", veh="generic EV", meth="EVRPTW where each station can serve as recharging or battery-swapping station; swap faster but costlier; model + algorithm with insights on when BSS helps.",
 data="EVRPTW-derived instances", q="Insights on when swapping is useful (esp. short time windows); numbers not retrieved.", lim="Unlimited battery stock at BSS assumed (not stated otherwise in abstract).", gaps="Swap-cabinet inventory dynamics.", sim="swap_vs_plugin; charging_queueing"))

add(id="ORS-021", st="peer_reviewed_paper", title="The two-echelon capacitated electric vehicle routing problem with battery swapping stations: Formulation and efficient methodology", au="Jie, Wanchen; Yang, Jun; Zhang, Min; Huang, Yongxi",
 venue="European Journal of Operational Research 272(3):879-904", date="2019-02", year="2019", doi="10.1016/j.ejor.2018.07.002", geo="Global", topics="two-echelon; battery swapping; column generation; ALNS", units="n/a",
 rel="high", reln="Peer-reviewed; abstract read", ver=CR+"; abstract read via Semantic Scholar",
 mx=dict(stype="optimisation_model", veh="EVs of two echelons with different capacity/range/consumption", meth="2E-EVRP-BSS integer program; hybrid column generation + ALNS (CG-ALNS); sensitivity of battery range vs emission reduction.",
 data="Generated instances", q="Not retrieved.", lim="Swap cost fixed; deterministic.", gaps="Micro-hub + 2W/3W echelon calibrated to real data.", sim="swap_vs_plugin; mixed_fleet"))

add(id="ORS-022", st="peer_reviewed_paper", title="The electric vehicle routing problem with time windows and synchronised mobile battery swapping", au="Raeesi, Ramin; Zografos, Konstantinos G.",
 venue="Transportation Research Part B: Methodological 140:101-129", date="2020-10", year="2020", doi="10.1016/j.trb.2020.06.012", geo="Global", topics="mobile battery swapping; synchronisation; two-level routing", units="n/a",
 rel="high", reln="Peer-reviewed; abstract read", ver=CR+"; abstract read via Semantic Scholar",
 mx=dict(stype="optimisation_model", veh="electric commercial vehicle; battery swapping van", meth="EVRPTW-SMBS: ECV delivery routes and battery-swapping-van routes synchronised in time and space; decomposition-based algorithms.",
 data="Generated instances", q="Benefits of BSVs and cost savings reported (figures not retrieved).", lim="Van fleet and battery stock assumptions.", gaps="Applicability to 2W swap networks (cabinet-based, not van-based).", sim="swap_vs_plugin"))

add(id="ORS-023", st="peer_reviewed_paper", title="Energy consumption estimation integrated into the Electric Vehicle Routing Problem", au="Basso, Rafael; Kulcsár, Balázs; Egardt, Bo; Lindroth, Peter; Sanchez-Diaz, Ivan",
 venue="Transportation Research Part D: Transport and Environment 69:141-167", date="2019-04", year="2019", doi="10.1016/j.trd.2019.01.006", geo="Sweden (Gothenburg area, per authors' affiliation; not verified)", topics="energy model; topography; speed profiles; two-stage EVRP", units="n/a",
 rel="high", reln="Peer-reviewed; abstract read", ver=CR+"; abstract read via Semantic Scholar",
 mx=dict(stype="optimisation_model", veh="electric commercial vehicle", meth="2sEVRP: road-link energy coefficients from topography, speed profile, powertrain efficiency and stop-and-go at intersections, linear in mass; first finds best paths between stops, then routes with battery/time-window constraints.",
 data="Road network with topography (details not retrieved)", q="Time and energy estimates 'significantly more precise than existing methods' (abstract).", lim="Deterministic; driving cycle approximated.", gaps="Uncertainty (addressed in ORS-034).", sim="congestion; cost_emissions_per_delivery"))

add(id="ORS-024", st="peer_reviewed_paper", title="Effects of ambient temperature on the route planning of electric freight vehicles", au="Rastani, Sina; Yüksel, Tuğçe; Çatay, Bülent",
 venue="Transportation Research Part D: Transport and Environment 74:124-141", date="2019-09", year="2019", doi="10.1016/j.trd.2019.07.025", geo="Turkey (Southern Turkey case study); Global benchmarks", topics="ambient temperature; HVAC load; fleet composition; ALNS", units="n/a",
 rel="high", reln="Peer-reviewed; abstract read", ver=CR+"; abstract read via Semantic Scholar",
 mx=dict(stype="optimisation_model", veh="electric freight vehicle", meth="EVRP with temperature-dependent energy (cabin heating/cooling, battery efficiency); MILP for small and ALNS for large instances; logistics company case study.",
 data="Benchmark instances; case study Southern Turkey", q="Route plans ignoring temperature may cause inefficient operations and disruptions (numbers not retrieved).", lim="Temperature treated deterministically.", gaps="Hot-climate 2W/3W (no HVAC but battery thermal effects).", sim="reliability; fleet_penetration"))

add(id="ORS-025", st="peer_reviewed_paper", title="An energy-efficient green-vehicle routing problem with mixed vehicle fleet, partial battery recharging and time windows", au="Macrina, Giusy; Laporte, Gilbert; Guerriero, Francesca; Di Puglia Pugliese, Luigi",
 venue="European Journal of Operational Research 276(3):971-982", date="2019-08", year="2019", doi="10.1016/j.ejor.2019.01.067", geo="Global", topics="mixed fleet; partial recharging; comprehensive energy model; matheuristic", units="n/a",
 rel="high", reln="Peer-reviewed; abstract read", ver=CR+"; abstract read via Semantic Scholar",
 mx=dict(stype="optimisation_model", veh="EV; ICE (light/medium duty)", meth="Mixed EV/ICE fleet, partial recharging, time windows; energy model with speed, acceleration, deceleration, load and gradients; LNS-embedded matheuristic; compares distance-proportional vs comprehensive energy models.",
 data="Small instances solved to optimality; larger heuristic tests", q="Not retrieved.", lim="Deterministic.", gaps="Calibration with field data.", sim="mixed_fleet; cost_emissions_per_delivery"))

add(id="ORS-026", st="peer_reviewed_paper", title="Routing a mix of conventional, plug-in hybrid, and electric vehicles", au="Hiermann, Gerhard; Hartl, Richard F.; Puchinger, Jakob; Vidal, Thibaut",
 venue="European Journal of Operational Research 272(1):235-248", date="2019-01", year="2019", doi="10.1016/j.ejor.2018.06.025", geo="Global", topics="mixed fleet; PHEV; hybrid genetic search; set partitioning", units="n/a",
 rel="high", reln="Peer-reviewed; abstract read", ver=CR+"; abstract read via Semantic Scholar",
 mx=dict(stype="optimisation_model", veh="ICE; PHEV; BEV", meth="Hybrid GA with local/large neighbourhood search; layered labelling to insert station visits and select fuel mode; set-partitioning recombination.",
 data="Benchmark instances", q="Not retrieved.", lim="Linear energy.", gaps="2W/3W PHEV analogues absent.", sim="mixed_fleet"))

add(id="ORS-027", st="peer_reviewed_paper", title="Conventional, Hybrid, or Electric Vehicles: Which Technology for an Urban Distribution Centre?", au="Lebeau, Philippe; De Cauwer, Cedric; Van Mierlo, Joeri; Macharis, Cathy; Verbeke, Wouter; Coosemans, Thierry",
 venue="The Scientific World Journal 2015:302867", date="2015-07-06", year="2015", doi="10.1155/2015/302867", geo="Belgium (Brussels urban distribution centre)", topics="fleet size and mix; technology choice; empirical energy model", units="EUR; km; kWh; %",
 rel="medium", reln="Peer-reviewed open access; small instances (5-25 shops); full text read on PMC", ver=CR+"; full text read (PMC4509519)", url="https://pmc.ncbi.nlm.nih.gov/articles/PMC4509519/",
 mx=dict(stype="optimisation_model", veh="e-quadricycle; e-small van; e-large van; e-truck; diesel; petrol; hybrid", meth="FSMVRPTW-EV with OLS energy model from 838 Nissan Leaf trips (R2=0.93) incl. auxiliary load as function of time and temperature; 10 vehicle models in 4 segments.",
 data="Real urban distribution case: 681 shops; samples of 5/10/25 shops; 3 min service; 15 C base temperature", q="25 shops: diesel-only fleet +7.5% cost, BEV-only <2% added cost vs optimal mixed (hybrid truck + e-small van); large e-van route needs ~25 kWh of 40 kWh but +12.5% cost; e-truck ~56 kWh of 80 kWh, ~10% costlier than hybrid truck.",
 lim="Small instances; Belgian cost data; single depot.", gaps="Scale; 2W/3W classes.", sim="mixed_fleet; fleet_penetration; TCO_breakeven"))

add(id="ORS-028", st="peer_reviewed_paper", title="The Time-dependent Electric Vehicle Routing Problem: Model and solution", au="Lu, Ji; Chen, Yuning; Hao, Jin-Kao; He, Renjie",
 venue="Expert Systems with Applications 161:113593", date="2020-12", year="2020", doi="10.1016/j.eswa.2020.113593", geo="Global", topics="time-dependent travel; speed and departure optimisation; IVNS", units="% gap",
 rel="high", reln="Peer-reviewed; abstract read", ver=CR+"; abstract read via Semantic Scholar",
 mx=dict(stype="optimisation_model", veh="generic EV", meth="TDEVRP: routes plus per-arc speed and departure time; ILP (CPLEX) and Iterated VNS with O(1) move evaluation and departure-time/speed optimisation.",
 data="Newly created instances", q="CPLEX solves only up to 15 customers; IVNS avg-to-best gap consistently <2.38% on large instances.", lim="Synthetic congestion profiles.", gaps="Calibrated urban speed profiles (e.g., Indian traffic).", sim="congestion"))

add(id="ORS-029", st="peer_reviewed_paper", title="A branch-cut-and-price algorithm for the time-dependent electric vehicle routing problem with time windows", au="Lera-Romero, Gonzalo; Miranda Bront, Juan José; Soulignac, Francisco J.",
 venue="European Journal of Operational Research 312(3):978-995", date="2024-02", year="2024", doi="10.1016/j.ejor.2023.06.037", geo="Global", topics="time-dependent travel and energy; exact BCP", units="n/a",
 rel="high", reln="Peer-reviewed; abstract read", ver=CR+"; abstract read via Semantic Scholar",
 mx=dict(stype="optimisation_model", veh="generic EV", meth="TDEVRPTW with time-dependent travel times and battery consumption, unifying time-dependent waiting/charging times; branch-cut-and-price.",
 data="Benchmark instances", q="Not retrieved.", lim="Exact method limited in size.", gaps="Argues most approaches assume distance-only energy, relevant where congestion strongly affects speeds.", sim="congestion; charging_queueing"))

add(id="ORS-030", st="peer_reviewed_paper", title="The electric vehicle routing problem with energy consumption uncertainty", au="Pelletier, Samuel; Jabali, Ola; Laporte, Gilbert",
 venue="Transportation Research Part B: Methodological 126:225-255", date="2019-08", year="2019", doi="10.1016/j.trb.2019.06.006", geo="Global", topics="robust optimisation; energy uncertainty; LNS", units="n/a",
 rel="high", reln="Peer-reviewed; abstract read", ver=CR+"; abstract read via Semantic Scholar",
 mx=dict(stype="optimisation_model", veh="electric freight vehicle", meth="Robust MILP guaranteeing no battery depletion under bounded consumption uncertainty (weather, road, driver); two-phase LNS for larger instances.",
 data="Generated instances", q="Not retrieved.", lim="Assumes routes completed without en-route recharging (urban setting).", gaps="Data-driven uncertainty sets.", sim="reliability; battery_degradation"))

add(id="ORS-031", st="peer_reviewed_paper", title="A stochastic electric vehicle routing problem under uncertain energy consumption", au="Spinelli, Andrea; Bezzi, Dario; Jabali, Ola; Maggioni, Francesca",
 venue="Transportation Research Part C: Emerging Technologies 183:105480", date="2026-02", year="2026", doi="10.1016/j.trc.2025.105480", geo="Global", topics="two-stage stochastic; SoC threshold recourse; ILS", units="n/a",
 rel="high", reln="Peer-reviewed; abstract read", ver=CR+"; abstract read via OpenAlex",
 mx=dict(stype="optimisation_model", veh="generic EV", meth="SEVRP-T: two-stage stochastic mixed-integer SOCP; recharge when SoC falls below threshold; ILS + set partitioning with scenario reduction.",
 data="Generated scenarios", q="Shows value of modelling stochastic consumption (numbers not retrieved).", lim="Scenario-based; computationally heavy.", gaps="Threshold policy realism for gig riders.", sim="reliability"))

add(id="ORS-032", st="peer_reviewed_paper", title="The electric two-echelon vehicle routing problem", au="Breunig, U.; Baldacci, R.; Hartl, R.F.; Vidal, T.",
 venue="Computers & Operations Research 103:198-210", date="2019-03", year="2019", doi="10.1016/j.cor.2018.11.005", geo="Global", topics="two-echelon; satellites; LNS; exact", units="n/a",
 rel="high", reln="Peer-reviewed; abstract read (arXiv 1803.03628 available)", ver=CR+"; abstract read",
 mx=dict(stype="optimisation_model", veh="large trucks (echelon 1); small EVs (echelon 2)", meth="E2EVRP: trucks to intermediate facilities, EVs with recharging for last mile; LNS metaheuristic and exact decomposition algorithm.",
 data="Benchmark instances", q="Optimal or near-optimal solutions reported (figures not retrieved).", lim="Linear energy; uncapacitated stations.", gaps="Micro-hub + 2W/3W echelon with swapping.", sim="mixed_fleet; fleet_penetration"))

add(id="ORS-033", st="peer_reviewed_paper", title="Deep Reinforcement Learning for the Electric Vehicle Routing Problem With Time Windows", au="Lin, Bo; Ghaddar, Bissan; Nathwani, Jatin",
 venue="IEEE Transactions on Intelligent Transportation Systems 23(8):11528-11538", date="2022-08", year="2022", doi="10.1109/TITS.2021.3105232", geo="Global", topics="deep RL; attention model; pointer network; EVRPTW", units="n/a",
 rel="high", reln="Peer-reviewed; abstract read", ver=CR+"; abstract read",
 mx=dict(stype="optimisation_model", veh="generic EV", meth="End-to-end DRL: attention + pointer network + graph embedding, policy gradient with rollout baseline.", data="Generated EVRPTW instances",
 q="Solves large EVRPTW instances efficiently (abstract; no gap figure retrieved).", lim="Learned policy quality vs metaheuristics not quantified here.", gaps="Learning methods for battery-swap and stochastic settings.", sim="peak_demand"))

add(id="ORS-034", st="peer_reviewed_paper", title="Dynamic stochastic electric vehicle routing with safe reinforcement learning", au="Basso, Rafael; Kulcsár, Balázs; Sanchez-Diaz, Ivan; Qu, Xiaobo",
 venue="Transportation Research Part E: Logistics and Transportation Review 157:102496", date="2022-01", year="2022", doi="10.1016/j.tre.2021.102496", geo="Luxembourg (traffic model)", topics="dynamic routing; safe RL; stochastic requests and energy", units="n/a",
 rel="high", reln="Peer-reviewed; abstract read", ver=CR+"; abstract read",
 mx=dict(stype="simulation", veh="electric commercial vehicle", meth="DS-EVRP: Safe RL trained offline with Monte Carlo simulation of stochastic requests and consumption; minimises expected energy while limiting depletion risk.",
 data="Luxembourg traffic model energy data; high-fidelity vehicle model", q="Energy savings while maintaining reliability (figures not retrieved).", lim="Single city; simulated demand.", gaps="Multi-vehicle charging interaction.", sim="reliability; congestion"))

add(id="ORS-035", st="conference_paper", title="Electrification of Urban Freight Transport - a Case Study of the Food Retailing Industry", au="Martins-Turner, Kai; Grahle, Alexander; Nagel, Kai; Göhlich, Dietmar",
 venue="Procedia Computer Science 170:757-763 (ANT 2020)", date="2020", year="2020", doi="10.1016/j.procs.2020.03.159", geo="Germany (Berlin)", topics="MATSim; agent-based simulation; VRP-generated tours; BEV trucks; WTW emissions", units="% tours; % cost; % GHG",
 rel="medium", reln="Peer-reviewed conference (Procedia); abstract read", ver=CR+"; abstract read",
 mx=dict(stype="simulation", veh="BEV trucks; diesel trucks", meth="Synthetic tours from VRP (fleet size/mix) simulated in MATSim for diesel and BEV; cost sensitivity to purchase price; well-to-wheel GHG.",
 data="Berlin food-retail freight model; public transport model network", q="56% of tours feasible without recharging, 90% with one recharge; transport cost +17% to +23%; GHG -26% to -96% depending on electricity mix.",
 lim="Trucks (not 2W/3W); synthetic demand.", gaps="Charging infrastructure modelled simply.", sim="fleet_penetration; cost_emissions_per_delivery; TCO_breakeven"))

add(id="ORS-036", st="peer_reviewed_paper", title="Analysing charging strategies for electric LGV in grocery delivery operation using agent-based modelling: An initial case study in the United Kingdom", au="Utomo, D.S.; Gripton, A.; Greening, P.",
 venue="Transportation Research Part E: Logistics and Transportation Review 148:102269", date="2021-04", year="2021", doi="10.1016/j.tre.2021.102269", geo="United Kingdom", topics="agent-based model; charging strategy; punctuality; e-vans", units="n/a",
 rel="high", reln="Peer-reviewed; abstract read", ver=CR+"; abstract read via Semantic Scholar",
 mx=dict(stype="simulation", veh="electric LGV (van); diesel van", meth="Agent-based model of a real retailer's home grocery delivery; tests charging power and strategy effects on late deliveries.",
 data="Real-world retailer operations (UK)", q="E-vans cannot match diesel performance with same fleet size; suitable charging strategy can minimise late deliveries (no figures retrieved).",
 lim="Single operator; vans.", gaps="2W/3W ABM with swapping.", sim="reliability; charging_queueing; fleet_penetration"))

add(id="ORS-037", st="peer_reviewed_paper", title="Discrete event simulation for battery-swapping station sizing for hybrid and electric motorcycles", au="Uribe, Alejandro; Fernández-Montoya, Mauricio; Vargas, Jhon; Osorio-Gómez, Gilberto; Montoya, Alejandro",
 venue="Journal of Cleaner Production 390:136155", date="2023-03", year="2023", doi="10.1016/j.jclepro.2023.136155", geo="Colombia (Medellín)", topics="DES; battery swapping; motorcycles; home delivery; station sizing", units="count of batteries/slots; minutes",
 rel="high", reln="Peer-reviewed; abstract read", ver=CR+"; abstract read via OpenAlex",
 mx=dict(stype="simulation", veh="e-motorcycle; hybrid motorcycle", meth="Delivery routes + dynamic particle (longitudinal) energy model per trip feed a DES of a swap station varying batteries, charging slots and motorcycles (up to 30 each).",
 data="Medellín home-delivery fleet scenario", q="Waiting times stabilise beyond a design point regardless of motorcycles in circulation; battery count/slots drive battery cycles per year; hybrids need fewer swaps (no numbers retrieved).",
 lim="Single station; synthetic routes.", gaps="Network of stations; routing-swap integration.", sim="swap_vs_plugin; charging_queueing; battery_degradation; peak_demand"))

add(id="ORS-038", st="peer_reviewed_paper", title="Deployment of battery-swapping stations: Integrating travel chain simulation and multi-objective optimization for delivery electric micromobility vehicles", au="Zhang, Fan; Lv, Huitao; Xing, Qiang; Ji, Yanjie",
 venue="Energy 290:130252", date="2024-03", year="2024", doi="10.1016/j.energy.2024.130252", geo="China (Nanjing)", topics="food delivery; e-bike/e-scooter; battery swapping; agent-based travel chain; NSGA-II", units="swaps/day; CNY; cabinets",
 rel="high", reln="Peer-reviewed; full-text passages read via Exa index", ver=CR+" (Crossref retried after rate limit); full-text passages read via Exa",
 mx=dict(stype="simulation", veh="delivery electric micromobility vehicles (e-2W)", meth="Activity-based agent travel-chain simulation of delivery riders' battery-swap demand, then NSGA-II siting of swap stations trading construction vs swap-travel cost.",
 data="466,021 delivery records of 157 riders from a local delivery platform (Gulou & Xuanwu districts); OSM for ~66 km2 core Nanjing", q="~1,200 riders, 50% swap penetration (~600 EMVs) -> 675 swaps/day with peaks 301 (11-12h) and 198 (17-18h); Pareto: construction 2.85-4.94 M CNY vs swap travel cost 196,000-9,700 CNY; 1-5 cabinets per station (avg ~2); +5% penetration -> +139 swaps, +0.48 M CNY; charging 3h vs 1h mean construction 4.29 M vs 2.74 M CNY.",
 lim="No routing of orders; single city; behaviour model assumptions.", gaps="Joint order dispatch + swapping; Indian context.", sim="swap_vs_plugin; peak_demand; charging_queueing; fleet_penetration"))

add(id="ORS-039", st="peer_reviewed_paper", title="Integrated location and routing optimization for the application of electric vehicles in on-demand delivery", au="Zhang, Shuzhu; Zheng, Haojie; Tian, Jinyue",
 venue="Journal of Industrial and Management Optimization 21(2):1176-1200", date="2025", year="2025", doi="10.3934/jimo.2024120", geo="Global (meal delivery setting)", topics="meal delivery; electric moped; battery-swap station location-routing; ALNS", units="n/a",
 rel="medium", reln="Peer-reviewed; abstract read", ver=CR+"; abstract read via OpenAlex",
 mx=dict(stype="optimisation_model", veh="electric moped (e-2W)", meth="Battery-swapping station location-routing for e-mopeds in meal delivery with station battery stock scale; improved ALNS vs Gurobi.",
 data="Generated instances", q="ALNS faster than Gurobi on small instances; sensitivity to BSS cost, driving range, demand (figures not retrieved).", lim="Static; synthetic.", gaps="Dynamic order arrival; rider behaviour.", sim="swap_vs_plugin; peak_demand"))

add(id="ORS-040", st="conference_paper", title="Agent-based Learning Approach to Electric Vehicle Routing Problem with Vehicle-to-Grid Supply and Battery Swapping", au="Narayanan, Ajay; Misra, Prasant; Ojha, Ankush; Gupta, Abhinav; Ghosh, Supratim; Vasan, Arunchandar",
 venue="CODS-COMAD 2023 (ACM), pp.185-193", date="2023-01-04", year="2023", doi="10.1145/3570991.3571049", geo="Bengaluru", topics="EVRPTW; battery swapping; V2G; learning agent; Bangalore postal network", units="km; kg; % cost; x speed-up",
 rel="medium", reln="Peer-reviewed ACM conference; industry lab (TCS Research); full-text passages read via Exa (ACM full HTML)", ver=CR+"; full text passages read (dl.acm.org fullHtml)",
 mx=dict(stype="optimisation_model", veh="generic e-LCV (range 115 km, 600 kg)", meth="CEVRPTW with V2G discharge and battery swapping; RL learning agent vs genetic algorithm and heuristics.",
 data="Solomon, Homberger; Bangalore postal network (post office locations from OpenStreetMap, chargers from OpenChargeMap; Haversine distances); 25/50/100 customers, 10 discharge, 5 swap stations; 10 EVs; return SoC >=20%", q="LA 5.65x faster than GA on average; GA up to ~29% lower cost; on Bangalore instances GA cost 11.5-29.9% lower than LA.",
 lim="Haversine (not road) distances; vehicle parameters generic not 2W/3W; synthetic demand.", gaps="Road-network times, congestion, 2W/3W energy models for Bengaluru.", sim="swap_vs_plugin; fleet_penetration"))

add(id="ORS-041", st="conference_paper", title="A Hybrid Planning System for Smart Charging of Electric Fleets", au="Garg, Kshitij; Narayanan, Ajay; Misra, Prasant; Vasan, Arunchandar; Bandhu, Vivek; Das, Debarupa",
 venue="AIMLSystems 2022 (ACM), pp.1-9", date="2022-10-12", year="2022", doi="10.1145/3564121.3564125", geo="India (TCS Research; datasets described as representative)", topics="depot charging; charger assignment; RL; online replanning", units="% cost",
 rel="medium", reln="Peer-reviewed ACM conference; abstract and passages read", ver=CR+"; abstract read via OpenAlex and passages via Exa",
 mx=dict(stype="optimisation_model", veh="last-mile EV fleet (generic)", meth="Day-ahead charger assignment by learning agent + greedy online replanning for arrival delays; baselines MILP/greedy.",
 data="Representative datasets 25-250 vehicles", q="LA 8.5-14% better than greedy on large instances; <22% from optimal on small; replanning 7-20% better than no-planning/no-replanning.",
 lim="Synthetic datasets.", gaps="Coupling with routing.", sim="charging_queueing; peak_demand; reliability"))

add(id="ORS-042", st="peer_reviewed_paper", title="Two-echelon vehicle planning for parcel E-commerce delivery: an application in a megacity using electric three-wheelers", au="Rincon-Garcia, Nicolas; Puertas, Edwin; Vásquez, Jenifer",
 venue="Technological Sustainability 5(3):348-372", date="2026-09-08", year="2026", doi="10.1108/techs-05-2026-0113", geo="Colombia (Bogotá Metropolitan Area)", topics="e-3W; two-echelon; transshipment point; developing-country megacity", units="% emissions",
 rel="medium", reln="Peer-reviewed (Emerald); recent, 0 citations; abstract read", ver=CR+"; abstract read via OpenAlex",
 mx=dict(stype="case_study", veh="e-3W; gasoline van; electric van; ICE 3W", meth="Fleet-planner interviews -> test instance; Python module wrapping existing VRP heuristic with heterogeneous fleet, clustering, optimal transshipment point, cost and emissions.",
 data="Bogotá parcel instance built from population density and income", q="E-3W strategy up to 76% emission reduction vs gasoline vans; e-3W lower acquisition and operating cost than e-vans.",
 lim="Single synthetic instance; interviews n=2.", gaps="Charging/swap for e-3W not detailed in abstract.", sim="mixed_fleet; cost_emissions_per_delivery; fleet_penetration"))

add(id="ORS-043", st="peer_reviewed_paper", title="Electric vehicles in the last mile of urban freight transportation: A sustainability assessment of postal deliveries in Rio de Janeiro-Brazil", au="de Mello Bandeira, Renata Albergaria; Goes, George Vasconcelos; Schmitz Gonçalves, Daniel Neves; D'Agosto, Márcio de Almeida; Oliveira, Cíntia Machado de",
 venue="Transportation Research Part D: Transport and Environment 67:491-502", date="2019-02", year="2019", doi="10.1016/j.trd.2018.12.017", geo="Brazil (Rio de Janeiro)", topics="e-tricycle; postal; sustainability assessment; emerging economy", units="% cost per route; % productivity; kg CO2e/month/route",
 rel="high", reln="Peer-reviewed; abstract read; numbers from secondary summaries (ORS-053, ORS-054)", ver=CR+"; abstract read (TRID/Semantic Scholar); numbers via CityLogistics summary and companion ANPET article",
 mx=dict(stype="case_study", veh="e-tricycle; electric LDV; diesel LDV", meth="Social-environmental-economic assessment of postal last-mile strategies (diesel LDV baseline, BEV LDV, e-tricycle) from a real operation.",
 data="Postal company operations in Rio de Janeiro", q="E-tricycle: -27.9% delivery cost per route, +26% productivity; electric LDV: +6.16% cost per route; e-tricycle GHG reduction 21.01 kg CO2e per route per month (companion paper).",
 lim="Single company; route-level not network optimisation.", gaps="Fleet-wide optimisation and charging.", sim="cost_emissions_per_delivery; mixed_fleet; TCO_breakeven"))

add(id="ORS-044", st="peer_reviewed_paper", title="Designing Low Emission Last Mile Networks: A Multi Objective Optimization Approach for Indian Urban E Commerce Distribution", au="Singh, Sanjit; Hinge, Punamkumar; Deb, Pinak; Shrivastava, Sanjay; Palsapkar, Rushikesh",
 venue="Journal of Distribution Science 24(2):31", date="2026-02-28", year="2026", doi="10.15722/jds.24.02.202602.31", geo="India", topics="India; multi-objective; heterogeneous fleet incl. 2W and EV; micro-fulfilment; time-dependent speeds", units="% CO2; % cost",
 rel="low", reln="Peer-reviewed (KCI-indexed journal) but abstract is generic on data ('representative data from major Indian metropolitan areas'); not Crossref-registered; 0 citations", ver="DOI not in Crossref (404); DOI resolves via doi.org to koreascience.or.kr; abstract read via OpenAlex",
 mx=dict(stype="optimisation_model", veh="conventional van; 2W; EV", meth="MIP minimising cost and CO2 with service levels; e-constraint + metaheuristic Pareto approximation; micro-fulfilment centres, congestion-dependent speeds, access restrictions.",
 data="'Representative data' from Indian metros (unspecified)", q="Low-emission configurations cut last-mile CO2 by 18-30% with cost increases typically <7%.",
 lim="Data provenance unclear; abstract only.", gaps="Transparent Indian instances.", sim="mixed_fleet; cost_emissions_per_delivery; congestion"))

add(id="ORS-045", st="conference_paper", title="Optimising Urban Electric Vehicle Charging Infrastructure: A Spatial Modelling Approach for Fleet Operators with Case Studies in Mumbai and Delhi", au="Olmez, Sedar; Kobayashi, Sachio",
 venue="Studies in Computational Intelligence (Springer), pp.415-424", date="2025", year="2025", doi="10.1007/978-3-031-82439-5_34", geo="India (Mumbai; Delhi)", topics="agent-based model; charger siting; fleet operator; k-means", units="% waiting time",
 rel="medium", reln="Peer-reviewed book chapter (conference); operator data undisclosed; passages read via Exa", ver=CR+"; passages read via Exa index",
 mx=dict(stype="simulation", veh="delivery EV fleet (type not specified)", meth="ABM of fleet demand -> k-means clustering -> charger location and slot capacity (linear in population density); before/after simulation.",
 data="One month of trips by 250 fleet vehicles (operator data), open charger data, census density", q="24 new charging locations: ~70% lower charger waiting time and charging-activity duration, ~20% lower time to reach a charger, ~70% lower total charging time.",
 lim="Vehicle type and operator unnamed; method simple.", gaps="Joint routing; swap alternative.", sim="charging_queueing; fleet_penetration"))

add(id="ORS-046", st="preprint", title="Emergent Charging Coordination in Electric Delivery Fleets", au="Vales-Alonso, Javier; Alcaraz, Juan J.",
 venue="arXiv:2609.07689", date="2026-09-07", year="2026", doi="10.48550/arXiv.2609.07689", geo="Global (20 cities on OpenStreetMap)", topics="decentralised charging; RL (PPO); NEAT; simulation; queueing", units="% shifts on time; minutes",
 rel="medium", reln="Preprint, not peer reviewed; abstract read", ver="arXiv abstract page and arXiv API metadata checked (DataCite DOI not in Crossref); abstract via OpenAlex",
 url="https://arxiv.org/abs/2609.07689",
 mx=dict(stype="simulation", veh="electric delivery vehicles (generic)", meth="Each vehicle runs same learned local policy using time budget and broadcast station occupancy; trained on 4 cities, tested zero-shot on 20.",
 data="OpenStreetMap networks of 20 cities; frozen scenarios calibrated by an oracle", q="Oracle 99.5% of shifts on time; nearest-station greedy 73%; threshold heuristics ~80% in contended cities; NEAT 96.8%, PPO 98.6%; per-session queue waits ~45 min -> <2 min.",
 lim="Preprint; synthetic scenarios.", gaps="Not calibrated to 2W/3W or swapping.", sim="charging_queueing; reliability; peak_demand"))

add(id="ORS-047", st="peer_reviewed_paper", title="Electric vehicles performing last-mile delivery in B2C e-commerce: An economic and environmental assessment", au="Siragusa, Chiara; Tumino, Angela; Mangiaracina, Riccardo; Perego, Alessandro",
 venue="International Journal of Sustainable Transportation 16(1):22-33", date="2020-11-19", year="2022", doi="10.1080/15568318.2020.1847367", geo="Italy (Milan)", topics="TCO; LCA; EV vs ICEV vans; B2C e-commerce", units="% GHG; years",
 rel="high", reln="Peer-reviewed; abstract read", ver=CR+"; abstract read",
 mx=dict(stype="TCO_model", veh="electric van; ICE van", meth="Total cost of ownership and life-cycle GHG comparison of EV vs ICEV for B2C last-mile in Milan by daily mileage.",
 data="Milan scenarios 20-120 km/day", q="EVs economically beneficial over 8-year timeframe; EV purchase price nearly double ICEV; GHG -17% (20 km/day) to -54% (120 km/day).",
 lim="Vans not 2W/3W; Italian grid.", gaps="Routing-integrated TCO.", sim="TCO_breakeven; cost_emissions_per_delivery"))

add(id="ORS-048", st="peer_reviewed_paper", title="Measuring delivery route cost trade-offs between electric-assist cargo bicycles and delivery trucks in dense urban areas", au="Sheth, Manali; Butrina, Polina; Goodchild, Anne; McCormack, Edward",
 venue="European Transport Research Review 11:11", date="2019-02-13", year="2019", doi="10.1186/s12544-019-0349-5", geo="USA (Seattle)", topics="e-cargo bike; route cost model; depot distance", units="miles; USD",
 rel="high", reln="Peer-reviewed open access; abstract read", ver=CR+" (retried after rate limit); abstract read via OpenAlex",
 mx=dict(stype="case_study", veh="e-cargo-bike; delivery truck", meth="Route cost-function comparison on an observed Seattle route and hypothetical scenarios varying DC distance, stops, stop spacing, parcels per stop.",
 data="Observed Seattle delivery route + literature parameters", q="E-cargo bikes cheaper than trucks when DC is <2 miles away (50 parcels/stop) or <6 miles (10 parcels/stop); trucks win for long distances/large drops.",
 lim="Single route; US costs.", gaps="Analogous thresholds for e-2W/3W vs vans in India.", sim="mixed_fleet; cost_emissions_per_delivery"))

add(id="ORS-049", st="peer_reviewed_paper", title="Feasibility of electric two and three-wheelers in Africa", au="Ayetor, Godwin Kafui; Mbonigaba, Innocent; Mashele, Joseph",
 venue="Green Energy and Intelligent Transportation 2(4):100106", date="2023-08", year="2023", doi="10.1016/j.geits.2023.100106", geo="Africa (multiple countries; South Africa LCA)", topics="e-2W; e-3W; feasibility; LCA; swapping standards", units="km; km/h; % market share",
 rel="medium", reln="Peer-reviewed; survey + LCA; abstract read", ver=CR+"; abstract read",
 mx=dict(stype="empirical_survey", veh="e-2W; e-3W; petrol scooter", meth="Surveys of start-ups, drivers, owners + SimaPro/Ecoinvent cradle-to-grave LCA of e-scooters.",
 data="Surveys in African countries; Ecoinvent 3.8", q="E2&3W 0.2% market share vs gasoline; average range 50 km and speed 50 km/h; overloading damages traction motors; in South Africa total e-scooter environmental impact exceeded petrol scooter's (coal grid) though health-related emissions lower.",
 lim="Not routing; survey sample sizes not retrieved.", gaps="No routing/fleet studies for African E2&3W found.", sim="fleet_penetration; cost_emissions_per_delivery; battery_degradation"))

# Support sources (registry only)
add(id="ORS-050", st="web_page", title="Emerging Trends in Logistics: New Models and Algorithms for Vehicle Routing (doctoral dissertation)", au="Goeke, Dominik", venue="TU Kaiserslautern (KLUEDO repository)", date="2018", year="2018", doi="",
 url="https://kluedo.ub.uni-kl.de/frontdoor/index/index/docId/5392", geo="Global", topics="dissertation; mixed fleet energy model", units="%; count", rel="high", reln="Doctoral dissertation by first author reproducing ORS-005 chapter", ver="Repository page/full text passages read via Exa index", mx=None)
add(id="ORS-051", st="dataset", title="Montoya et al. 2017 - E-VRP-NL instances (VRP-REP 2016-0020)", au="VRP-REP / Montoya et al.", venue="VRP-REP repository", date="2017", year="2017", doi="",
 url="https://vrp-rep.org/datasets/item/2016-0020.html", geo="Global", topics="benchmark instances; charging breakpoints", units="Wh; h; km/h", rel="high", reln="Official instance repository of ORS-007", ver="ZIP downloaded (data/raw/ORS/vrprep_montoya2017) and XML parsed", mx=None)
add(id="ORS-052", st="dataset", title="E-VRPTW instances (Schneider, Stenger & Goeke 2014) - mirror on The VRP Web", au="The VRP Web (mirror)", venue="vrp.dorronsoro.es", date="", year="", doi="",
 url="https://vrp.dorronsoro.es/data/instances/evrp/c101_21.txt", geo="Global", topics="benchmark instances", units="abstract units", rel="medium", reln="Third-party mirror; parameters consistent with Kucukoglu et al. description", ver="Instance text read via Exa index (c101_21, rc101_21)", mx=None)
add(id="ORS-053", st="web_page", title="Electric vehicles in the last mile: a sustainability assessment of postal deliveries in Brazil", au="Ploos van Amstel, Walther (CityLogistics.info)", venue="CityLogistics.info", date="2019-01-26", year="2019", doi="",
 url="https://www.citylogistics.info/research/electric-vehicles-in-the-last-mile-a-sustainability-assessment-of-postal-deliveries-in-brazil/", geo="Brazil (Rio de Janeiro)", topics="summary of ORS-043", units="%", rel="medium", reln="Secondary summary of a peer-reviewed paper", ver="Page text read via Exa", mx=None)
add(id="ORS-054", st="peer_reviewed_paper", title="Sustentabilidade na última milha da distribuição postal em áreas urbanas mediante adoção de triciclos elétricos", au="Oliveira, Cintia Machado de; Bandeira, Renata Albergaria de Mello; Góes, George Vasconcelos; Gonçalves, Daniel Neves Schmitz; D'Agosto, Marcio de Almeida",
 venue="Transportes (ANPET)", date="2018-11-04", year="2018", doi="", url="https://transportes.anpet.org.br/anpet/article/view/1525", geo="Brazil (Rio de Janeiro)", topics="e-tricycle; postal; emissions", units="%; g/month/route; kg CO2e/month/route",
 rel="medium", reln="Peer-reviewed Brazilian journal companion study; abstract (Portuguese) read", ver="Journal article page read via Exa (no DOI captured)", mx=None)

os.makedirs(f"{base}/registry", exist_ok=True); os.makedirs(f"{base}/literature", exist_ok=True)
with open(f"{base}/registry/sources_ORS.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, quoting=csv.QUOTE_MINIMAL)
    w.writerow(["source_id","source_type","title","authors_or_org","venue","publication_date","url","doi","geography","topics","units_reported","reliability","reliability_notes","verification","accessed_date"])
    for p in P:
        url = p.get("url") or (f"https://doi.org/{p['doi']}" if p["doi"] else "")
        w.writerow([p["id"],p["st"],p["title"],p["au"],p["venue"],p["date"],url,p["doi"],p["geo"],p["topics"],p["units"],p["rel"],p["reln"],p["ver"],ACC])
with open(f"{base}/literature/matrix_ORS.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, quoting=csv.QUOTE_MINIMAL)
    w.writerow(["source_id","authors","title","venue","year","doi","url","study_type","geography","vehicle_types","methodology","datasets_used","quantitative_findings","limitations","research_gaps","simulation_relevance","verified"])
    n=0
    for p in P:
        m = p.get("mx")
        if not m: continue
        n+=1
        url = p.get("url") or (f"https://doi.org/{p['doi']}" if p["doi"] else "")
        verified = "yes" if "Crossref" in p["ver"] or "arXiv" in p["ver"] or "doi.org" in p["ver"] else "no"
        w.writerow([p["id"],p["au"],p["title"],p["venue"],p["year"],p["doi"],url,m["stype"],p["geo"],m["veh"],m["meth"],m["data"],m["q"],m["lim"],m["gaps"],m["sim"],verified])
print("registry rows", len(P), "matrix rows", n)
