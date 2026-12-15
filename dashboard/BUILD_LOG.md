# Build log

- 2026-12-15 Branch `dashboard` created from `main`. `EV_LastMile_Build_Plan.md` left untracked as instructed. No file outside `dashboard/` changed.
- Step 1: web research via helper agents and `pdftotext` on harness-saved PDFs (see `data_supplement/retrieval_log.md`);
  supplement CSVs written; `build_data.py` and `tests/test_data.py` written, tests pass (11 tests).
- Step 2: static site in `public/` (plain HTML/CSS/ES modules; Chart.js 4.6.3 and Leaflet 1.9.4 vendored from npm into `public/vendor/`, licences copied).
  Sections: overview, cost (two TCO charts + calculator), charging (counts chart, OSM map, side-by-side table, matched ratios, registrations),
  adoption (rider concerns, Delhi-NCR contrast, earnings, WTP, pledges vs actuals), context (hourly speed, working-day table, dark-store counts), data and sources (filterable table, limitations).
- QA: `tests/qa.mjs` (Playwright 1280px and 390px): no console errors, no failed non-tile requests, no horizontal overflow, calculator interaction free of NaN.
  OpenStreetMap tile requests failed in the sandbox (9 per page); markers and attribution still render, tiles may load on a normal connection.
  Screenshots in `qa/`. `tests/calc.test.mjs` (node:test, 7 tests) covers the cost arithmetic.
- Traceability: every chart, table and tile reads records from `public/data/*.json`; calculator defaults are fetched by record id (the page throws if an id is missing).
  Prose captions quote a few numbers (for example 5,066 rent, 9,876 goods e-3W); each is a record shown elsewhere on the page.
- Step 3 review (professor pass): reworded the problem statement to sourced figures (no unsupported "mostly petrol" or "growing" claims); findings limited to
  within-study comparisons; added Key findings (6, each with source and verification badges, derived values flagged) and "What the data cannot tell us";
  added presentation mode (`js/present.js`), chart PNG and sources CSV exports (`js/exports.js`), `README.md`.
  QA extended: export downloads, presentation-mode stepping, both widths. Everything clean except blocked map tiles.
- Step 4: scenario simulator section (banner, analytic tab with lines and price-sensitivity heat map, charging-queue simulation tab run in a Web Worker with main-thread fallback).
  Engine `sim.js` (seeded, common random numbers, 30-200 replications, t-intervals, paired differences); 18 JS tests (time monotonic, energy and pack conservation, finite capacity, no negative queues, no orders, no chargers, zero spare packs, simultaneous arrivals, reproducibility).
  Added varied starting charge after a first run showed all riders depleting together (an artefact of identical starts).
  EV-share sweep (E1) not built (priority order). QA extended: analytic interaction, worker run, reproducibility with the same seed, 9 metric rows, no NaN.
