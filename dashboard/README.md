# EV-Based Last-Mile Delivery in Bengaluru: a secondary-data dashboard

Static, interactive dashboard for the course project *Freight Transportation Systems and Logistics (CV375TGH)*. It analyses **secondary data only**
(the repo's Phase 1 tables plus a small supplement collected on 15 Dec 2026) and includes a cost calculator and a clearly labelled scenario simulator.
It contains no primary survey data and no synthetic datasets. Everything lives in this folder; no file elsewhere in the repo was changed.

## Run it

Full step-by-step for teammates: [SETUP.md](SETUP.md). What each tab shows: [FRONTEND_GUIDE.md](FRONTEND_GUIDE.md).
Quickest start (prints a clickable link and opens the browser): `python3 dashboard/serve.py`


```sh
cd dashboard/public
python3 -m http.server 8000      # then open http://localhost:8000
```

No build step. Chart.js 4.6.3 and Leaflet 1.9.4 are vendored in `public/vendor/` (MIT and BSD-2 licences included). The map loads OpenStreetMap tiles from the internet;
everything else works offline.

## Panels

Overview tiles; Key findings and "what the data cannot tell us"; 1 Cost analysis (published TCO per km, cost calculator); 2 Charging infrastructure gap
(counts, OSM map, side-by-side count table, matched EV-per-charger ratios, registrations); 3 Adoption and barriers (rider concerns, earnings by group, willingness to pay, pledges vs actuals);
4 Operating context (hourly speed profile, working-day table, dark-store counts); 5 Scenario simulator (analytic break-even with price-sensitivity map; discrete-event plug-in versus swap queue simulation run in a Web Worker; EV-share sweep not built); 6 Data and sources (searchable table of every record, limitations, credits).
Presentation mode (button in the nav): larger text, one section at a time, arrow keys to step, Esc to exit, data table hidden.
Exports: "Download chart PNG" above each chart; "Export sources as CSV" in the data section.

## Folder structure

```
dashboard/
  build_data.py          reads repo tables + supplement, writes public/data/*.json (standard library only)
  data_supplement/       supplement CSVs (same columns as repo tables + verification, retrieval_id), source registry, retrieval_log.md
  public/                the static site: index.html, css/, js/ (ES modules), vendor/, data/ (generated JSON)
  tests/                 test_data.py (data), calc.test.mjs and sim.test.mjs (JavaScript), qa.mjs (Playwright browser QA)
  qa/                    QA screenshots at 1280px and 390px
  GAP_LIST.md  DATA_NOTES.md  BUILD_LOG.md
```

## Data flow

`data/secondary/*.csv` (repo, verification status joined from `docs/simulation_parameter_inventory.csv` by `record_id`) and `dashboard/data_supplement/*.csv`
-> `python3 -I dashboard/build_data.py` -> `public/data/{cost,charging,adoption,context,sim_params,sources,limitations,manifest}.json` -> charts, tables and calculators.
Rows with a held status are excluded; pending rows show an *unverified* badge, supplement rows *supplement-read*, midpoints and divisions *derived*.

Rebuild and test:

```sh
python3 -I dashboard/build_data.py
python3 -I dashboard/tests/test_data.py
node --test dashboard/tests/calc.test.mjs dashboard/tests/sim.test.mjs
# browser QA (needs Playwright with Chromium and a server on port 8765):
PW_DIR=<folder containing node_modules/playwright> node dashboard/tests/qa.mjs
```

## Credits and licence caveats

Dataset compiled by Aryan Gupta (AryanGupta21/last-mile-delivery); map data &copy; OpenStreetMap contributors, ODbL 1.0.
**The source repository is private and has no licence file. This dashboard must not be published publicly without the dataset owner's permission.**
Raw downloads in the research archive carry their own licences (for example redistribution limits on some datasets); this dashboard uses only the committed typed tables and the supplement.
Supplement sources are cited with URL and access date; their text was not redistributed.

## Main data caveats

- Published TCO figures come from different studies, cities, years and assumptions and are not like-for-like. The Bengaluru TCO (TERI 2020) is for 4-wheelers.
- Most repo records are *pending* in the repo's own verification; *checked* means one cited value was confirmed.
- Station counts disagree by definition and date; the OSM list is a partial extract, not a count.
- The Bengaluru rider survey (IND-072) is a quota sample that over-represents EV riders.
- The calculator and simulator output "model results under stated assumptions", not measurements.
