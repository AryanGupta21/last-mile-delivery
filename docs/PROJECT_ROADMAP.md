# Project roadmap — EV-based last-mile delivery (Bengaluru case study)

## Architecture

```
Literature survey  ─┐
(papers, reports,   │
 policies)          ├─► Unified research dataset ─► Statistical analysis ─► Simulation engine ─► Fleet optimisation ─► Interactive dashboard
Questionnaire      ─┘   (validated inputs +          (patterns,              (routing, battery,     (optimal EV          (cost, emissions,
survey (riders,          source registry)             correlations,           traffic, charging      adoption %)          efficiency,
customers, fleets)                                     distributions)          queues)                                     recommendations)
```

Primary focus: Indian urban last-mile delivery with electric two-wheelers and three-wheelers. Bengaluru is the primary case study. International studies are used for comparison and methods. Drones, robots and V2G are low priority.

## Phase 1 — Literature survey and secondary data (current)

- 30–50 verified research papers and 15–25 government/industry reports, mostly 2018–2026 plus foundational work
- PRISMA-inspired screening with search logs
- Deliverables:
  - `reports/` — comprehensive literature survey (IEEE references), research gap analysis, dataset suitability report, missing-data report
  - `literature/` — literature review matrix, PRISMA log, IEEE reference list
  - `registry/source_registry.csv` — every source with URL, date, geography, units, reliability
  - `data/secondary/` — structured CSV/JSON numerical data, each value typed (claimed / measured / survey / official / modelled / assumed)
  - `docs/simulation_parameter_inventory.csv` — every parameter the simulation needs, with values found, ranges, and gaps

## Phase 2 — Primary survey infrastructure (starts after Phase 1)

1. Google Apps Script / Python that creates three Google Forms (riders on petrol and electric vehicles; customers of food, grocery and e-commerce delivery; fleet operators), each 3–5 minutes, with branching, validation, multiple choice, Likert and numeric questions.
2. Forms linked to Google Sheets, with an export pipeline to CSV and JSON in `data/primary/`. Target 150–200 real responses.
3. Separate synthetic response generator (Python) for testing: 150–200 configurable records, seeded, distributions calibrated from Phase 1, internally consistent (vehicle type ↔ distance ↔ energy ↔ hours ↔ deliveries), schema-validated, exported to CSV, JSON and a separate Google Sheets test tab. Every record flagged `is_synthetic = true` and stored only in `data/synthetic/`.
4. Survey analytics: demographics, EV adoption, rider operating costs, travel and delivery patterns, charging and swapping preferences, adoption barriers, customer willingness to pay, correlations, petrol vs EV comparison.

## Phase 3 — Simulation, optimisation and dashboard

- Experiments: EV share 0–100%, TCO and break-even distance, cost and emissions per delivery, charging capacity and queueing, swapping vs plug-in, peak-hour demand, battery degradation, congestion, delivery reliability, optimal mixed fleet.
- Inputs flow from `data/secondary/` (literature), `data/primary/` (real survey) and `data/synthetic/` (testing only), kept separate throughout.

## Phase 4 — Report

## Data separation rule

Primary responses, secondary research data and synthetic test data live in separate folders and are never mixed in one file. Synthetic data is used only to test the pipeline and is always labelled as synthetic.
