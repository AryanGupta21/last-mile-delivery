# Takeover audit · 15 December 2026

No Git repository, CLAUDE.md or agent file. [File-level baseline](initial_inventory.csv) records paths, sizes, hashes and parse results for 591 files (572 distinct hashes). No changes to originals. docs contains the roadmap and schema. research_notes and reports are empty of content, as are primary and synthetic data. scripts/collection includes dormant table writers. All tracks have raw material under data/raw. Original CSV widths passed. Five JSON failures include two empty MKT responses, an arXiv lookup, OCM and SIM core. Repeated MDRP files and shared PDFs/DOIs must not inflate counts. Some planned full-text directories are empty.

|Track|Initial state and next output|
|---|---|
|IND|86 sources, 17 reviews, screening and four industry tables. Verify claims and synthesize.|
|BLR|Six tables, 620 rows. Recover missing sources, check speed derivation.|
|POL|95 registry rows and PDFs. Extract timeline, scope, matrix and screening.|
|CHG|56 OSM records in CSV/JSON. Recover remaining tables and check boundaries.|
|MKT|Writer and searches only. Export and verify specifications.|
|INT|Writer and raw studies. Export and assess transfer.|
|TCO|Writer and PDFs. Export and check assumptions.|
|ORS|54 sources, 49 reviews. Reconstruct screening and check identifiers.|
|DAT|Samples and scripts. Catalogue licences and suitability.|
|DEM|18 sources, eight reviews, log and 47 inputs. Check benchmark parameters.|
|SIM|28 sources, ten reviews, log and 70 inputs. Review modelling limits.|

All partial. First recover missing exports, then check BLR, DAT and policy alongside bibliographic and quantitative evidence, then consolidate, document gaps and validate. Web search, local Python, pdftotext and archived Crossref/OpenAlex responses available. No Firecrawl or Playwright MCP exposed. No external account needed.
