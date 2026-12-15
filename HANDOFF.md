# Copy everything below into your research agent

You are taking over an existing academic study, **Data-Driven Feasibility Assessment and Simulation of Electric Vehicles for Urban Last-Mile Delivery: A Bengaluru Case Study**. Work as a transportation research analyst and evidence reviewer. The open folder is the project root. Continue Phase 1 only. Preserve previous work and start by inspecting the actual files. Do not generate surveys, synthetic responses, simulations or dashboards.

## Read in this order

1. Read README.md, AGENTS.md, docs/RESEARCH_PROGRESS.md and docs/RESEARCH_CHANGELOG.md. Check Git status and inventory the folders. Distinguish the historical intake audit from today's files. Never discard local edits.
2. Read docs/MASTER_RESEARCH.md in full. Identify the research questions, populations, decision criteria, conflicting evidence and proposed experiments E1–E10. Check docs/PROJECT_ROADMAP.md and docs/DATA_SCHEMAS.md for conventions.
3. Read reports/verification.md before trusting any number. Review reports/BLR.md, POL.md, DAT.md, simulation_methods.md and gaps_and_questionnaire.md. Use docs/parameter_gaps.csv to distinguish literature gaps from questions requiring actual field measurements.
4. Run python3 -I scripts/check_handoff.py from the root. Inspect CSVs with a CSV parser, including quoted commas and multiline fields. Count current statuses instead of assuming the snapshot below is still current. Do not run the full phase1.py rebuild on a clone. Raw files are intentionally omitted. Retrieve needed evidence individually using permitted public sources, and never execute downloads.
5. Trace a worked example before adding evidence. Find IND-072 in docs/simulation_parameter_inventory.csv, then join source_id to registry/source_registry.csv and literature/review_matrix.csv. Compare BLR-014 and the DOI. They describe the same quota sample. Check Tables 3 and 4 using check_url or the original source. Explain why the sample's EV share cannot estimate Bengaluru adoption. Check literature/record_screening.csv, screening_log.csv and reports/doi_checks.csv for review history. A URL response or DOI match establishes no numerical result by itself.

## Starting snapshot, 15 December 2026

All eleven tracks have saved work. MKT covers markets and vehicles, ORS routing, CHG charging and emissions, TCO economics, POL regulation, BLR city conditions, IND industry and rider behaviour, DAT public datasets, INT international comparisons, DEM demand and SIM future simulation methods.

The central registry has 658 IDs. The review has 157 rows covering 146 distinct identifiers. The catalogue assesses 17 datasets. Of 1,702 parameter rows, 553 have selected value checks, 1,141 are pending and eight are held. These counts include repeated evidence. The 33 fieldwork requirements describe missing measurements. This is a scoping review with partial verification. No optimal EV share or citywide break-even distance has been established.

## First work session

After a short state summary, proceed directly with a bounded verification batch. Start with the eight held rows. Look for official VAHAN registration evidence for BLR-007, the original road project report for BLR-024, the dated Karnataka platform estimate for BLR-042, police subtype counts for BLR-016 and an authoritative elevation source for BLR-064. Never substitute a similar number from a different population or year. Keep unresolved items held and record attempted searches and access limits. Then prioritize E2–E5 inputs including real loaded range, fees, downtime, compatible chargers, usable battery capacity and replacement costs.

For each claim, retain record ID, source ID, exact URL, title, publication and access dates, page or table, population, geography, period, original and standardized units, measurement method, evidence class, limitations and decision. Separate manufacturer claims, observations, surveys, models and assumptions. Keep competing values and distinguish corporate targets from actual deployment. Avoid counting repeated papers or using overseas benchmarks as Bengaluru estimates.

Save each batch in the relevant track tables and research notes. Preserve row order and IDs. Document corrections in the consolidation logic or a tracked correction file so future rebuilds retain them. Keep central tables consistent and run the read-only check again. Update docs/MASTER_RESEARCH.md, docs/RESEARCH_PROGRESS.md and docs/RESEARCH_CHANGELOG.md before stopping. Report changed files, evidence checked, remaining uncertainties and the next exact task. Do not publish or push changes without authorization.
