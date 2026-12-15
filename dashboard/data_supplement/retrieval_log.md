# Retrieval log (Step 1B)

Access date for every entry: 2026-12-15. Pages were opened through the `web-fetch` helper agent, which returns what the page says; PDFs
were saved by the harness and converted with `pdftotext` (text extraction only, nothing executed). Numbers come from opened pages or
documents, never from search snippets. Search snippets are listed only as leads.

## Successful reads (each supplement row cites one of these in `retrieval_id`)

| ID | What was opened | Result |
|---|---|---|
| R01 | Flipkart Stories page (SUP-001) | Read in full. No PDF link; page does not use the name "Last-Mile Leap"; barrier charts are images, so barrier percentages NOT recorded. |
| R02 | The News Minute article (SUP-002) | Read in full. Sample size, fieldwork dates and commissioner not stated. |
| R03 | CUTS PDF (SUP-003), 53 pp, pdftotext | Read. Bengaluru chapter is largely qualitative (interviews); only Tables 2 and 14 give numbers. Table 2 printed share inconsistent with its own counts. |
| R04 | ICCT blog page (SUP-004) | Read. Four INR/km figures without stated assumptions. |
| R05 | ICCT 2021 working paper PDF (SUP-005), pdftotext | Read for context (INR 7/kWh electricity, FAME-II caps). No value recorded: figures are 2020-2030 projections for Delhi-type use. |
| R06 | TERI Part II PDF (SUP-006), 138 pp, pdftotext | Read. Bengaluru organised-logistics TCO is for 4-wheelers only; 3W TCO is Surat/Delhi. |
| R07 | Citizen Matters article (SUP-007) | Read in full. Its figures relay CSTEP, PIB, NIE and BESCOM; originals not opened. |
| R08 | BioEnergy Times article (SUP-008) | Read in full. Relays transport department data via Times of India. |
| R09 | Outlook Business article (SUP-009) | Read in full. Many unattributed claims; low quality tier. |
| R10 | PIB release 13 Jan 2026 (SUP-010) PDF printout | Read via pdftotext. |
| R11 | PIB release 12 May 2026 (SUP-011) PDF printout | Read via pdftotext. |
| R12 | Gazette S.O. 3626(E), 7 Aug 2025 (SUP-012) | Read via pdftotext (English section). |
| R13 | PM E-DRIVE operational guidelines 30.09.2024 (SUP-013), 53 pp | Read via pdftotext, paras 2.6 and 3.1. |
| R14 | CEEW report June 2025 (SUP-014) | Read via pdftotext, key findings and tariff section. |
| R15 | Inc42 article 11 Apr 2026 (SUP-015) | Read (page text cut at about 40k of 78k characters; article body is in the part read). |

## Failed, partial or unusable

| ID | Target | What happened | Consequence |
|---|---|---|---|
| F01 | CEEW publication landing page | HTTP 403 | Report PDF obtained from a different CEEW URL (R14). |
| F02 | Deccan Herald BESCOM award article; Deccan Herald "all charged up" article | HTTP 403, both | No numbers taken. Related figures only via Citizen Matters (R07), flagged secondary. |
| F03 | Vahan4 dashboard | HTTP 200 but tables empty; banner says it was discontinued after 15 Aug 2026; "New Public Dashboard" link not fetched | No Vahan numbers. Registration figures come from BioEnergy Times (R08) and repo MKT rows. |
| F04 | PM E-DRIVE portal, pib.gov.in guessed URL | HTTP 500 and 403 | Used the gazette and guidelines PDFs instead. |
| F05 | investkarnataka.gov.in | DNS failure | Karnataka EV policy text not read. |
| F06 | Ather, Mahindra Last Mile, Piaggio pages | 403 / 404 / DNS failure | No manufacturer prices from those sites. Repo TCO-050 rows kept as-is. |
| F07 | BCG 2023 article | Page read, but it contains no numbers (full report behind a link not given) | Nothing recorded. |
| F08 | Mercom India (Karnataka Clean Mobility Policy) | Intro only, then sign-in wall | Delivery-fleet provisions NOT read. |
| F09 | TVS iQube price page | Page read with truncation; "starting from" prices with asterisk and no date; city not shown | NOT recorded (repo already has TCO-049 iQube price). |
| F10 | Bengaluru CNG price | Web search only: aggregator sites conflict (INR 91.10, 97, 106.2 per kg). No distributor page opened | NOT recorded. Repo has two CNG rows (TCO-030, INR 99 and 88.95); both shown, flagged. |
| F11 | KERC/BESCOM EV tariff page | BESCOM home page fetched, no tariff; tariff pages not fetched | Repo KERC rows (CHG-004, TCO-027) used. |
| F12 | Karnataka goods e-3W road tax and incentive amounts | Not found on any page read | Left as a labelled user-assumption input. |

## Searches run (leads only)

1. "Bengaluru CNG price per kg today IGL Adani Gas Bengaluru" - aggregator pages only (see F10).
2. "PM E-DRIVE guidelines e-2W incentive Rs 5,000 per kWh cap ..." - found the official PDFs later read as R12 and R13. Search summary claimed a 31 Jul 2026 e-2W extension and e-3W cap figures: snippet-only, NOT recorded.
3. "Karnataka Electric Vehicle policy 2025-30 road tax exemption ..." - led to R15 and F08.
4. "CEEW cost of ownership ... INR per km 2025 report" - led to the PDF read as R14.

Retrieval entries with their records are in `supplement_*.csv`; sources in `source_registry_supplement.csv`.
