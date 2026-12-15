# Electric vehicles for urban last-mile delivery in Bengaluru

Can electric two- and three-wheelers meet delivery promises in Bengaluru while cutting running cost and emissions and preserving rider income?

This repository holds **Phase 1: a secondary-data research base** (sourced tables, literature screening and verification notes) and an **interactive dashboard** built on top of it. It was assembled for the experiential-learning project of *Freight Transportation Systems and Logistics (CV375TGH)*.

> **Private repository, no licence.** Do not publish the repository or the dashboard publicly without the dataset owner's permission.

## Contents

- [Quick start](#quick-start)
- [The dashboard](#the-dashboard)
- [Research base](#research-base)
- [Repository layout](#repository-layout)
- [Data quality and limits](#data-quality-and-limits)
- [Contributing](#contributing)
- [Credits and licences](#credits-and-licences)

## Quick start

```sh
gh repo clone AryanGupta21/last-mile-delivery
cd last-mile-delivery
python3 dashboard/serve.py
```

This prints `http://localhost:8000/` and opens your browser. You need only Python 3: no install and no build step. Full instructions, including rebuilding data and running tests, are in [dashboard/SETUP.md](dashboard/SETUP.md).

To check the research tables instead (standard library only; it validates structure and references, not the underlying research):

```sh
python3 -I scripts/check_handoff.py
```

## The dashboard

A static site that turns the secondary tables, plus a small web-research supplement, into an interactive analysis. Every number shows its source and verification status.

| Tab | What it does |
|---|---|
| Overview and Findings | Headline figures, six sourced key findings, and what the data cannot tell us |
| Cost | Published cost per km (Bengaluru and Karnataka first, other cities as comparators) and a cost calculator |
| Charging | Station counts by source, an OpenStreetMap map, EV-per-charger ratios and registrations |
| Adoption | Rider concerns, earnings by rider group, willingness to pay, company pledges versus deployment |
| Context | Speed by hour, rider working day, dark-store counts |
| Simulator | Break-even distance and a plug-in versus battery-swap queue simulation (illustrative, not calibrated to Bengaluru orders) |
| Data and sources | Searchable table of every record, limitations, CSV export |

Extras: presentation mode, chart PNG export. See [dashboard/FRONTEND_GUIDE.md](dashboard/FRONTEND_GUIDE.md) for a tab-by-tab guide and [dashboard/README.md](dashboard/README.md) for the architecture.

## Research base

Start here if you are new to the research:

1. [Master review](docs/MASTER_RESEARCH.md) for findings, and the [progress handover](docs/RESEARCH_PROGRESS.md) for open work.
2. [Verification limits](reports/verification.md) before using the [parameter inventory](docs/simulation_parameter_inventory.csv).
3. Trace any claim through the [source registry](registry/source_registry.csv), [review matrix](literature/review_matrix.csv) and [screening log](literature/screening_log.csv).
4. [Data schemas](docs/DATA_SCHEMAS.md) and the [project roadmap](docs/PROJECT_ROADMAP.md) explain the table formats and the phases.

Working with a coding agent? Open the repository root and paste the [handoff prompt](HANDOFF.md); see also [AGENTS.md](AGENTS.md).

## Repository layout

```
dashboard/     interactive site, data build, tests, supplement (see dashboard/README.md)
data/secondary/  typed secondary tables (CSV), one file per topic
docs/          master review, progress, schemas, roadmap, parameter inventory
literature/    screening logs, review matrices, references
registry/      source registry (one row per source, with IDs and URLs)
reports/       verification notes, gap lists, per-track reports
scripts/       collection and check scripts (review before running)
```

## Data quality and limits

- Most parameter rows are still pending verification; check the status badge or the inventory before relying on a value.
- Published cost figures come from different studies, cities, years and assumptions and are not like-for-like. The only Bengaluru total-cost study found covers 4-wheelers (2020).
- Charging counts disagree by definition and date; the OpenStreetMap list is a partial extract.
- There are no Bengaluru order logs or dark-store locations. The simulator uses literature parameters and clearly tagged assumptions.
- Primary and synthetic data are excluded from this repository.
- Raw downloads stay local because source licences vary, including redistribution limits on some datasets. Links into `data/raw` describe the author's local archive. A clone cannot reproduce the original full build without the source snapshots and `pdftotext`.
- Historical scripts may overwrite tables or contain machine-specific paths, particularly the CHG scripts. Review them before use, and never regenerate the audit to hide missing evidence.

## Contributing

Work on a branch and open a pull request. Keep original IDs, URLs, dates and page references, record unknowns instead of guessing, and do not carry overseas estimates over as local observations. Update the progress notes and changelog in `docs/` when you finish a milestone.

## Credits and licences

Dataset compiled by Aryan Gupta (AryanGupta21/last-mile-delivery). Dashboard built for the CV375TGH project. Charging map data &copy; OpenStreetMap contributors under [ODbL](https://www.openstreetmap.org/copyright). Chart.js and Leaflet are bundled under their own licences in `dashboard/public/vendor/`. Check the [dataset catalogue](reports/DAT_catalogue.csv) for access and licence notes, keep attribution, and check permissions before sharing extracts further.
