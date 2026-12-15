# Electric vehicles for urban last-mile delivery in Bengaluru

Phase 1 investigates whether electric two- and three-wheelers can meet delivery promises while reducing costs and emissions and preserving rider income.

**New collaborator?** Clone the private repository, open the repository root in your coding agent and paste the [handoff prompt](HANDOFF.md). No installation is required to read the research. If you received a folder directly, open the directory containing this README.

```sh
gh repo clone AryanGupta21/last-mile-delivery
cd last-mile-delivery
python3 -I scripts/check_handoff.py
```

The optional check uses only Python's standard library. It validates table structure and references, without verifying the underlying research.

- Read the [master review](docs/MASTER_RESEARCH.md) for findings and the [handover](docs/RESEARCH_PROGRESS.md) for open work.
- Check [verification limits](reports/verification.md) before using the [parameter inventory](docs/simulation_parameter_inventory.csv).
- Trace claims through the [source registry](registry/source_registry.csv), [review matrix](literature/review_matrix.csv) and [screening log](literature/screening_log.csv).

## Interactive dashboard

The [dashboard](dashboard/README.md) turns the secondary tables (plus a small web-research supplement) into an interactive site: cost per km, a cost calculator, charging gap and map, adoption and barriers, operating context, and a clearly labelled scenario simulator (plug-in charging vs battery swapping). It uses secondary data only and every number carries its source and verification status.

```sh
python3 dashboard/serve.py
```

This prints a link (http://localhost:8000/) and opens your browser. No install or build step is needed, only Python 3.

- [Setup for a fresh clone](dashboard/SETUP.md)
- [What each tab shows](dashboard/FRONTEND_GUIDE.md)
- [Data notes and limits](dashboard/DATA_NOTES.md) and [gap list](dashboard/GAP_LIST.md)

The dashboard is a presentation layer over the committed tables. It does not change the research files, and the simulator is not calibrated to Bengaluru order data.

## What travels with this repository

The repository includes research documents, secondary tables, bibliographic metadata, QA results and collection scripts. Raw downloads stay local because source licences vary, including redistribution restrictions on Meituan. Links into data/raw and paths in the original audit describe the author's local archive. Primary and synthetic data are excluded. See the [dataset catalogue](reports/DAT_catalogue.csv) for access and licence notes. Keep attribution and check permissions before sharing extracts further. Charging map data © OpenStreetMap contributors under [ODbL](https://www.openstreetmap.org/copyright).

Use the committed tables directly. A clone cannot reproduce the original full build without the source snapshots and pdftotext. The original hash audit includes local files such as .DS_Store. Never regenerate the audit to hide missing evidence. Historical scripts may overwrite tables or contain machine-specific paths, particularly the CHG scripts. Review them before use.
