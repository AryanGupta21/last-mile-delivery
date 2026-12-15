#!/usr/bin/env python3
"""Build MKT track CSVs (registry, literature matrix, PRISMA log, secondary data).

All values were transcribed by hand from sources read on 2026-12-15 (see
research_notes/EV last mile delivery survey/MKT_notes.md). This script only
writes them out with correct CSV quoting; it does not fetch anything.
Run: python3 -I scripts/collection/MKT_build_tables.py  (from project root)
"""
import csv
import os

BASE = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
ACC = "2026-12-15"


def write(path, header, rows):
    full = os.path.join(BASE, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, quoting=csv.QUOTE_MINIMAL)
        w.writerow(header)
        for r in rows:
            assert len(r) == len(header), (path, r)
            w.writerow(r)
    print(f"{path}: {len(rows)} rows")


# ---------------------------------------------------------------- registry
REG_H = ["source_id", "source_type", "title", "authors_or_org", "venue", "publication_date", "url", "doi",
         "geography", "topics", "units_reported", "reliability", "reliability_notes", "verification", "accessed_date"]
S = []


def src(sid, stype, title, org, venue, date, url, doi, geo, topics, units, rel, reln, ver):
    S.append([sid, stype, title, org, venue, date, url, doi, geo, topics, units, rel, reln, ver, ACC])


src("MKT-001", "government_report", "India's Booming Gig and Platform Economy: Perspectives and Recommendations on the Future of Work", "NITI Aayog", "NITI Aayog", "2022-06-27",
    "https://www.niti.gov.in/sites/default/files/2023-02/25th_June_Final_Report_27062022.pdf", "", "India", "gig workers; workforce projection", "million workers; % of workforce",
    "high", "Official govt think-tank; but 2020-21 onward figures are projections, indirect estimation method", "PDF text excerpts read (Table 14)")
src("MKT-002", "web_page", "Gig Economy India Statistics 2026 (summarising Economic Survey 2025-26, PIB 29 Jan 2026)", "Xflow (blog)", "", "2026-08-10",
    "https://www.xflowpay.com/blog/gig-economy-india-statistics", "", "India", "gig workers; e-Shram", "million workers",
    "medium", "Secondary summary of Economic Survey 2025-26 / PIB; primary PIB release not opened", "web page read; primary not verified")
src("MKT-003", "company_disclosure", "Swiggy Q2 FY2026 Shareholders' Letter", "Swiggy Ltd", "", "2025-10-30",
    "https://www.swiggy.com/corporate/wp-content/uploads/2025/10/Q2-FY2026-Shareholder-letter.pdf", "", "India", "food delivery; quick commerce; delivery partners; dark stores", "orders; INR; sq ft; count",
    "high", "Listed-company disclosure; company-defined KPIs", "PDF excerpts read")
src("MKT-004", "company_disclosure", "Swiggy Q4 FY2026 Shareholders' Letter", "Swiggy Ltd", "", "2026-05-08",
    "https://www.swiggy.com/corporate/wp-content/uploads/2026/05/Q4-FY2026-Shareholder-letter.pdf", "", "India", "quick commerce; dark stores; orders per store", "orders/dark store/day; count; INR",
    "high", "Listed-company disclosure", "PDF excerpts read")
src("MKT-005", "company_disclosure", "Swiggy Limited Annual Report 2025-26", "Swiggy Ltd", "", "2026-07-23",
    "https://www.swiggy.com/corporate/wp-content/uploads/2026/07/annual-report-2025-26.pdf", "", "India", "quick commerce; delivery partners", "orders; INR crore; count",
    "high", "Audited annual report", "PDF excerpts read")
src("MKT-006", "company_disclosure", "Eternal Ltd Annual Report 2025-26", "Eternal Ltd (Zomato, Blinkit)", "", "2026-07-29",
    "https://b.zmtcdn.com/investor-relations/Eternal_Annual_Report_2025-26.pdf", "", "India", "quick commerce; Blinkit; delivery partners; delivery radius", "orders; INR; count; km",
    "high", "Audited annual report", "PDF excerpts read")
src("MKT-007", "company_disclosure", "Swiggy Limited Red Herring Prospectus (Oct 28, 2024)", "Swiggy Ltd", "SEBI filing", "2024-10-28",
    "https://www.swiggy.com/corporate/wp-content/uploads/2024/10/Swiggy-Limited-RHP-Final-Filing-Version-October-28-2024.pdf", "", "India", "delivery partners; orders per partner; delivery charges", "count; INR/order; orders/partner",
    "high", "Regulatory prospectus", "PDF excerpts read (risk factor 3 table)")
src("MKT-008", "industry_report", "Annual India EV Report Card FY2025", "JMK Research & Analytics", "", "2025-04-17",
    "https://jmkresearch.com/wp-content/uploads/2025/04/EV-Annual-Report-Card-FY2025_JMK-Research.pdf", "", "India", "EV sales; e-2W; e-3W", "units; %",
    "high", "Vahan-based compilation (1,434 RTOs); industry analyst", "PDF excerpts read")
src("MKT-009", "industry_report", "Annual India EV Report Card FY2026", "JMK Research & Analytics", "", "2026-05-01",
    "https://jmkresearch.com/annual-india-ev-report-card-fy2026", "", "India", "EV sales; e-2W; e-3W", "units; %",
    "high", "Vahan-based compilation", "summary web page read")
src("MKT-010", "industry_report", "India EV Report FY24-25", "EVreporter", "", "2025-05-09",
    "https://evreporter.com/wp-content/uploads/2025/05/EVreporter-India-EV-Report-FY24-25.pdf", "", "India; Karnataka", "EV sales; state profiles", "units; %",
    "high", "Vahan (1,378 of 1,479 RTOs) + Telangana portal", "PDF excerpts read")
src("MKT-011", "news", "Centre reports Karnataka EV registrations for the first time amid record national uptake", "ETAuto (Economic Times)", "ETAuto", "2025-12-04",
    "https://auto.economictimes.indiatimes.com/news/industry/centre-reports-karnataka-ev-registrations-for-the-first-time-amid-record-national-uptake/125765549", "", "Karnataka; Bengaluru", "EV registrations", "units",
    "medium", "News report of central govt VAHAN data release (likely Parliament reply); primary not opened", "web page read")
src("MKT-012", "web_page", "Karnataka electric vehicle (EV) registrations", "vehiclestats.in", "", "2026-12-11",
    "https://vehiclestats.in/states/karnataka/electric/", "", "Karnataka", "EV registrations; share", "units; %",
    "medium", "Third-party aggregation of Vahan dashboard; method documented", "web page read")
src("MKT-013", "web_page", "Electric vehicle (EV) registrations in India in FY 2024-25", "vehiclestats.in", "", "2026-12-11",
    "https://vehiclestats.in/electric/years/2024-25/", "", "India", "EV registrations; share", "units; %",
    "medium", "Third-party aggregation of Vahan dashboard", "web page read")
src("MKT-014", "government_report", "Global EV Outlook 2025: Trends in other light-duty electric vehicles", "International Energy Agency", "IEA", "2025",
    "https://www.iea.org/reports/global-ev-outlook-2025/trends-in-other-light-duty-electric-vehicles", "", "Global; India", "e-2W; e-3W; sales share", "units; %",
    "high", "Intergovernmental agency; India figure cites trade press", "web page read")
src("MKT-015", "ngo_think_tank_report", "Global two- and three-wheeler market monitor, 2025", "International Council on Clean Transportation (ICCT)", "ICCT research brief", "2026-08-28",
    "https://theicct.org/wp-content/uploads/2026/08/ID-641-%E2%80%93-Global-23W-monitor_research-brief_final-2.pdf", "", "Global; India; China", "e-2W sales; international comparison", "units; %",
    "high", "Reputable NGO; compiled sales data", "PDF excerpts read")
src("MKT-016", "ngo_think_tank_report", "Roadmap for 100% Delivery Electrification in Delhi", "RMI (with Delhi govt partners)", "RMI", "2022-04-26",
    "https://rmi.org/app/uploads/2022/04/roadmap_for_100_percent_delivery_electrification_in_delhi.pdf", "", "Delhi", "delivery duty cycle; km/day; EV range", "km/day; INR/day",
    "medium", "Pilot-based figures; Delhi not Bengaluru; 2022", "PDF excerpts read")
src("MKT-017", "industry_report", "Electrifying Progress: Scaling Zero Emission Deliveries in India", "Prosus", "", "2025-09-11",
    "https://www.prosus.com/~/media/Files/P/prosus-corp-v2/our-impact-pdf/scaling-zero-emissions-deliveries-india-report.pdf", "", "India", "EV penetration; delivery fleets", "%",
    "medium", "Investor in Swiggy (conflict of interest); own analysis of Vahan", "PDF excerpts read")
src("MKT-018", "ngo_think_tank_report", "Socio-economic Impact Assessment of Food Delivery Platform Workers", "National Council of Applied Economic Research (NCAER)", "NCAER", "2023-08-28",
    "https://ncaer.org/wp-content/uploads/2023/08/NCAER_Report_Platform_Workers_August_28_2023.pdf", "", "India (28 cities)", "daily distance; zone radius; shifts", "km/day; km",
    "high", "Telephone survey n=924 of one platform's workers, Apr-May 2022; platform-commissioned (Zomato) per media", "PDF excerpts read (sections 5.3.3-5.3.4)")
src("MKT-019", "ngo_think_tank_report", "Working and Living Conditions of App-based Gig Workers in India", "PAIGAM / University of Pennsylvania (UPIASI), FES India", "", "2024-03",
    "https://tgpwu.org/wp-content/uploads/2024/03/Report-Final-Print-1.pdf", "", "India (8 cities incl. Bengaluru)", "daily distance; hours; waiting time", "% of respondents; km/day",
    "medium", "Large survey (5,082 delivery persons) but worker-union-affiliated; categorical bins only", "PDF excerpts read")
src("MKT-020", "ngo_think_tank_report", "Understanding Food Delivery Platform: Delivery Persons' Perspective", "School of Public Policy and Governance, TISS", "TISS", "2019-10-17",
    "https://tiss.ac.in/uploads/files/Online_Food_Delivery_Platform_syz696J.pdf", "", "Delhi-NCR", "pay rates; working radius; shift times", "INR/order; km",
    "low", "Student field survey n=158, Delhi-NCR, 2019; dated rate cards", "PDF excerpts read")
src("MKT-021", "industry_report", "Express Logistics in Motion", "Redseer Strategy Consultants", "", "2025-04-02",
    "https://redseer.com/wp-content/uploads/2025/03/India-Express-Logistics-Marketl.pdf", "", "India", "e-commerce shipments; quick commerce shipments", "billion shipments",
    "medium", "Consultancy estimate; Redseer totals differ across its own reports", "PDF excerpts read")
src("MKT-022", "industry_report", "Industry Report (Indian 3PL market) prepared by Redseer for Shadowfax IPO", "Redseer for Shadowfax Technologies", "Offer document", "2026-01-06",
    "https://shadowfax.in/investor-relations/offer-documents/shadowfax_india_3rd_party_logistics_market_industry_report.pdf", "", "India", "e-commerce shipments; quick commerce; food delivery market", "billion shipments; INR; USD",
    "medium", "Consultancy estimate in IPO document; one INR figure garbled in text", "PDF excerpts read")
src("MKT-023", "industry_report", "Think Quick Commerce: Unlocking the $90Bn Opportunity", "Redseer Strategy Consultants with Google", "", "2026-10-05",
    "https://services.google.com/fh/files/blogs/google_redseer_think_quickcommerce.pdf", "", "India", "quick commerce GMV; hyperlocal market", "USD bn",
    "medium", "Consultancy estimate", "PDF excerpts read")
src("MKT-024", "industry_report", "How India Shops Online 2026", "Bain & Company (with Flipkart)", "", "2026-04-08",
    "https://www.bain.com/insights/how-india-shops-online-2026", "", "India", "e-retail; quick commerce GMV", "USD bn; %",
    "medium", "Consultancy estimate; calendar-year basis", "web page read")
src("MKT-025", "company_disclosure", "How India Swiggy'd 2025 (press release)", "Swiggy Ltd", "", "2025-12-23",
    "https://www.swiggy.com/corporate/press-release/how-india-swiggyd-2025-a-feast-for-the-fast-the-foodie-and-the-future", "", "India; Bengaluru", "meal-time demand; delivery km", "orders; km",
    "medium", "Marketing release; data 1 Jan-30 Nov 2025; internal inconsistency on km", "web page read")
src("MKT-026", "company_disclosure", "How India Swiggy'd Its Way Through 2024 (press release)", "Swiggy Ltd", "", "2024-12-26",
    "https://www.swiggy.com/corporate/press-release/how-india-swiggyd-its-way-through-2024-a-deep-dive-into-the-nations-eatopia", "", "India", "meal-time demand; delivery km", "orders; km",
    "medium", "Marketing release; data 1 Jan-22 Nov 2024", "web page read")
src("MKT-027", "news", "Zomato's biggest market in 2025 ... 18.72 lakh orders", "Mint", "Livemint", "2026-01-01",
    "https://www.livemint.com/news/india/delhincr-tops-as-zomatos-largest-market-of-2025-hungry-indians-placed-18-72-lakh-orders-at-this-time-of-the-day-11767249368409.html", "", "India", "peak minute; city volumes", "orders",
    "medium", "Reports Zomato's own year-end recap", "web page read")
src("MKT-028", "news", "Rs102 an hour, 38 workdays a year: Deepinder Goyal shares how much gig workers made in 2025", "CNBC TV18", "CNBC TV18", "2026-01-02",
    "https://www.cnbctv18.com/india/deepinder-goyal-says-delivery-workers-earned-%E2%82%B9102-an-hour-in-2025-ws-l-19813394.htm", "", "India", "earnings per hour; working days; hours", "INR/h; days/yr; h/day",
    "medium", "Company CEO statement reported by press", "web page read")
src("MKT-029", "news", "Zomato's delivery partners earned an average of Rs28,000 a month in 2024", "CNBC TV18", "CNBC TV18", "2025-01-20",
    "https://www.cnbctv18.com/market/earnings/zomato-delivery-partners-earned-an-average-of-rs-28000-a-month-in-2024-19543336.htm", "", "India", "delivery partners; login hours", "count; h/day; days/yr",
    "medium", "Company CEO statement reported by press", "web page read")
src("MKT-030", "news", "Salaries for quick commerce delivery execs higher than food delivery: report (Morgan Stanley)", "Economic Times (ETtech)", "Economic Times", "2024-11-25",
    "https://m.economictimes.com/tech/technology/salaries-for-quick-commerce-delivery-execs-higher-than-food-delivery-report/articleshow/115659626.cms", "", "India", "delivery distance; orders per partner", "km/order; orders/month",
    "medium", "Press summary of a broker report (not read directly)", "web page read")
src("MKT-031", "company_disclosure", "Fueling India's Growth with 20+ Million Green Deliveries Every Month", "Yulu", "Yulu blog", "2025-12-22",
    "https://www.yulu.bike/blogposts/yulu-powers-350-million-e-commerce-deliveries", "", "India", "deliveries per rider; EV fleet share; top speed", "orders/day; %; km/h",
    "low", "Company marketing claim", "web page read")
src("MKT-032", "news", "How India's quick commerce boom gave Yulu a second life", "Mint", "Livemint", "2025-05-27",
    "https://www.livemint.com/companies/yulu-quick-commerce-dex-bike-ev-rental-delivery-electric-bikes-gig-workers-blinkit-zepto-swiggy-instamart-zypp-zomato-11748341506176.html", "", "Bengaluru; Mumbai", "e-2W rental; deliveries per day; swap stations", "orders/day; INR/month; count",
    "medium", "Journalism with company claims and rider anecdotes", "web page read")
src("MKT-033", "web_page", "This Startup Has Deployed Over 48,000 E-Bikes in 12 Indian Cities", "NITI Aayog Frontier Tech Hub (as-is startup submission)", "", "2026-09-30",
    "https://frontiertech.niti.gov.in/story/with-vehicles-in-cities-this-startup-is-popularizing-e-bikes-in-india", "", "India", "Yulu fleet; km/day; battery", "km/day; count",
    "low", "Page states it is an as-is submission not validated by NITI", "web page read")
src("MKT-034", "news", "India's delivery boom is putting 2030 EV ambitions to the test", "ETEntrepreneur (Economic Times)", "Economic Times", "2026-11-16",
    "https://entrepreneur.economictimes.indiatimes.com/news/long-reads/indias-delivery-boom-is-putting-2030-ev-ambitions-to-the-test/135887957", "", "India", "EV share of delivery fleets", "%; count",
    "medium", "Press report quoting Eternal annual report, Swiggy AGM and a Flipkart survey", "web page read")
src("MKT-035", "news", "Electric two-wheeler rental firms charge up for gig delivery boom", "Business Standard", "Business Standard", "2026-11-09",
    "https://www.business-standard.com/industry/news/electric-two-wheeler-rental-firms-charge-up-for-gig-delivery-boom-126110901554_1.html", "", "India", "daily km; rental cost", "km/day; INR/day",
    "medium", "Operator (Zypp) CEO statements", "web page excerpt read (paywalled)")
src("MKT-036", "ngo_think_tank_report", "Exploring the Potential of Last Mile Transportation as an Enabler for Green Jobs", "CUTS International (CCIER)", "", "2022-11-16",
    "https://cuts-ccier.org/pdf/exploring-the-potential-of-last-mile-transportation-as-an-enabler-for-green-jobs.pdf", "", "Bengaluru; Delhi; Jaipur; Lucknow", "Bengaluru e-2W delivery fleet", "count",
    "medium", "NGO field study; data vintage ~2021-22", "PDF excerpts read")
src("MKT-037", "news", "Flipkart Minutes pulls ahead of Instamart in quick-commerce race: report (CLSA)", "Mint", "Livemint", "2026-08-26",
    "https://www.livemint.com/industry/retail/flipkart-minutes-pulls-ahead-of-instamart-in-the-quick-commerce-race-report-11787744442310.html", "", "Bengaluru; India", "dark stores by city", "count",
    "medium", "Press summary of CLSA broker mapping (5 platforms, top-10 cities)", "web page read")
src("MKT-038", "dataset", "Dark stores in Bengaluru: how many, which apps and which areas", "Rewalto", "", "2026-12-04",
    "https://rewalto.com/data/dark-stores/city/bengaluru", "", "Bengaluru", "dark stores", "count",
    "medium", "Weekly scrape of 7 apps' store lists incl. JioMart and DMart; definition broader than others", "web page read")
src("MKT-039", "web_page", "Quick Commerce Statistics India 2026 / Market Share", "Darkstoretracker", "", "2026-10-14",
    "https://darkstoretracker.com/quick-commerce-market-share-india", "", "Bengaluru; India", "dark stores; orders per store", "count; orders/store/day",
    "low", "Third-party tracker; methods not fully documented", "web page read")
src("MKT-040", "web_page", "Bangalore Quick Commerce Report 2026", "QuickCommerceMap", "", "2026-07",
    "http://quickcommercemap.com/reports/bangalore-quick-commerce-2026", "", "Bengaluru; Karnataka", "dark stores", "count",
    "low", "Third-party store-locator snapshot (July 2026), 5 platforms", "web page read")
src("MKT-041", "news", "Blinkit vs Zepto vs Instamart: Who gets the most orders from each dark store", "Business Today", "Business Today", "2026-12-12",
    "https://www.businesstoday.in/latest/trends/photo/blinkit-vs-zepto-vs-instamart-who-gets-the-most-orders-from-each-dark-store-572688-2026-12-12", "", "India", "orders FY26; dark stores", "orders; count",
    "medium", "Press compilation of company filings", "web page read")
src("MKT-042", "web_page", "Quick commerce in India 2026: size, growth and risks", "Velcro Ventures Research", "", "2026-12-09",
    "https://velcroventures.in/research/quick-commerce-india-2026", "", "India", "dark stores; orders; NOV per store", "count; orders; INR lakh/store/day",
    "low", "Secondary compilation of filings with own arithmetic", "web page read")
src("MKT-043", "web_page", "Ather 450X vs Ola S1 Pro vs TVS iQube S vs Bajaj Chetak comparison review", "Autocar India", "Autocar India", "2022-10-08",
    "https://www.autocarindia.com/bike-comparison-reviews/ather-450x-vs-ola-s1-pro-vs-tvs-iqube-s-vs-bajaj-chetak-ev-scooter-comparison-425976", "", "Mumbai", "real-world range", "km",
    "medium", "Run-to-empty test, 1 rider per scooter, Mumbai; not peer reviewed", "web page read")
src("MKT-044", "web_page", "Ola S1 Pro review: True range verified", "Autocar India", "Autocar India", "2022-03-01",
    "https://www.autocarindia.com/bike-reviews/ola-s1-pro-real-world-review-range-tested-423691", "", "India (city)", "real-world range", "km",
    "medium", "Run-to-empty media test", "web page read")
src("MKT-045", "web_page", "Ather 450X Gen 3 real world range tested, explained", "Autocar India", "Autocar India", "2022-10-31",
    "https://www.autocarindia.com/bike-news/ather-450x-gen-3-real-world-range-tested-explained-426188", "", "India (city)", "real-world range", "km",
    "medium", "Run-to-empty media test", "web page read")
src("MKT-046", "web_page", "Bajaj Chetak C2501 Real World Range Tested and Explained", "Autocar India", "Autocar India", "2026-10-05",
    "https://www.autocarindia.com/auto-features/bajaj-chetak-c2501-real-world-range-tested-and-explained-441124", "", "Mumbai", "real-world range; efficiency", "km; km/kWh",
    "medium", "Run-to-empty media test, South Mumbai loop, Sport mode", "web page read")
src("MKT-047", "web_page", "Ather 450X Gen 3 Real-world Road Test Review", "ZigWheels", "ZigWheels", "2022-10-09",
    "http://www.zigwheels.com/reviews-advice/reviews/ather-450x-gen-3-real-world-road-test-review-feels-more-like-gen-2.1/47307", "", "India", "real-world range", "km",
    "medium", "Media drain test, 75 kg rider", "web page read")
src("MKT-048", "web_page", "Last e-scooter standing: Ather 450X vs Chetak vs Ola S1 Pro vs TVS iQube S", "Overdrive", "Overdrive", "2022-11-29",
    "https://www.overdrive.in/reviews/last-e-scooter-standing-ather-450x-vs-chetak-vs-ola-s1-pro-vs-tvs-iqube-s/", "", "India", "claimed vs tested range", "km; kWh",
    "medium", "Media drain test, mixed Eco+Sport", "web page read")
src("MKT-049", "web_page", "Honda Activa fuel economy tested and explained", "Autocar India", "Autocar India", "2025-11-22",
    "https://www.autocarindia.com/auto-features/honda-activa-fuel-economy-tested-and-explained-439020", "", "Mumbai", "ICE fuel economy", "km/l",
    "medium", "Tank-to-tank media test", "web page read")
src("MKT-050", "web_page", "Honda Activa price, mileage (ARAI and user reported)", "ZigWheels", "ZigWheels", "2026-10-06",
    "https://www.zigwheels.com/honda-bikes/activa-6g/", "", "India", "ICE fuel economy; price", "km/l; INR",
    "medium", "ARAI figure as published; user figure is self-reported average", "web page read")
src("MKT-051", "web_page", "Hero Splendor Plus price, mileage (ARAI and user reported)", "ZigWheels", "ZigWheels", "2026-09-26",
    "https://www.zigwheels.com/hero-bikes/splendor-plus/", "", "India", "ICE fuel economy; price", "km/l; INR",
    "medium", "ARAI figure as published; user figure is self-reported average", "web page read")
src("MKT-052", "manufacturer_spec", "Splendor+ product page", "Hero MotoCorp", "", "2026-11-25",
    "https://www.heromotocorp.com/en-in/motorcycles/splendor-plus.html", "", "India", "ICE fuel economy", "km/l",
    "medium", "Manufacturer claim (70 kmpl with E20)", "web page read")
src("MKT-053", "manufacturer_spec", "TVS iQube product page", "TVS Motor Company", "", "2026-12",
    "https://www.tvsmotor.com/electric-scooters/tvs-iqube?variant=iqube", "", "India", "e-2W specs", "kWh; km; km/h; INR",
    "medium", "Manufacturer claim (IDC)", "web page read")
src("MKT-054", "manufacturer_spec", "Rizta Spec Sheet (SEP 2025)", "Ather Energy", "", "2025-09",
    "https://media.atherenergy.com/Rizta-Spec-Sheet.pdf", "", "India", "e-2W specs", "kWh; km; km/h",
    "medium", "Manufacturer claim; differs from 2025 brochure", "PDF excerpts read")
src("MKT-055", "manufacturer_spec", "Digital Rizta Brochure 2025", "Ather Energy", "", "2025-08-30",
    "https://media.atherenergy.com/Ather-Rizta-Brochure.pdf", "", "India", "e-2W specs", "kWh; km",
    "medium", "Manufacturer claim; differs from spec sheet", "PDF excerpts read")
src("MKT-056", "manufacturer_spec", "Ola S1 Pro Gen 3 product page", "Ola Electric", "", "2026-12",
    "https://www.olaelectric.com/s1pro-gen3", "", "India", "e-2W specs", "kWh; km; km/h; INR",
    "medium", "Manufacturer claim (IDC)", "web page read")
src("MKT-057", "manufacturer_spec", "VIDA VX2 Owner's Manual (Nepal edition)", "Hero MotoCorp (VIDA)", "", "2026-07-08",
    "https://www.vidaworld.com/content/dam/global-vida/np/en-np/owner-manual/Vida-VX2_Owner-Manual.pdf", "", "Nepal/India", "IDC vs WMTC vs real-world range", "km; kWh",
    "medium", "Manufacturer declares IDC, WMTC and 'real world' range side by side; Nepal edition", "PDF excerpts read")
src("MKT-058", "manufacturer_spec", "Hero MotoCorp expands VIDA Evooter VX2 line-up with new 3.4 kWh variant (press release)", "Hero MotoCorp", "", "2025-11-10",
    "https://www.heromotocorp.com/content/dam/hero-aem-website/in/en-in/company-section/press-releases/2025/november-pdf/hero_motocorp_expands_vida_evooter_vx2_line_upwith_new_3_4_kwh_variant_further_strengthening_its_electric_mobility_portfolio_10112025.pdf", "", "India", "e-2W specs; BaaS price", "km; INR; INR/km",
    "medium", "Manufacturer claim", "PDF excerpts read")
src("MKT-059", "manufacturer_spec", "Okinawa Dual 100", "Okinawa Autotech", "", "2026",
    "https://okinawascooters.com/scooters/dual-100", "", "India", "delivery e-2W specs", "kWh; km; kg; INR",
    "medium", "Manufacturer claim ('ideal test conditions')", "web page read")
src("MKT-060", "manufacturer_spec", "DeX GR product page", "Yulu", "", "2026",
    "https://www.yulu.bike/products/dex-gr", "", "India", "delivery e-2W specs", "kg",
    "medium", "Manufacturer page gives cargo capacity only", "web page read")
src("MKT-061", "manufacturer_spec", "Bajaj RE E-TEC 9.0 product page", "Bajaj Auto", "", "2026",
    "http://www.bajajauto.com/three-wheelers/ev-re", "", "India", "e-3W specs", "kWh; km; km/h; INR",
    "medium", "Manufacturer claim (ARAI certified)", "web page read")
src("MKT-062", "manufacturer_spec", "Altigreen neEV electric 3 wheeler", "Altigreen Propulsion Labs", "", "2026",
    "https://altigreen.com/vehicle/cargo/electric-3-wheeler", "", "India", "e-3W specs", "kWh; km; km/h",
    "medium", "Manufacturer claim", "web page read")
src("MKT-063", "manufacturer_spec", "Piaggio Ape E-Xtra FX Max", "Piaggio Vehicles Pvt Ltd", "", "2026",
    "https://www.piaggio-cv.co.in/electric/ape-e-xtra-fx-max", "", "India", "e-3W specs", "kWh; km; kW",
    "medium", "Manufacturer page is internally inconsistent (range 130+/-5 vs 115+/-5 km; 8.34 vs 8 kWh)", "web page read")
src("MKT-064", "web_page", "Euler Motors HiLoad EV price, specs", "CMV360", "", "2026",
    "https://www.cmv360.com/three-wheelers/euler/hiload-ev", "", "India", "e-3W specs; price", "kWh; km; kg; INR",
    "low", "Aggregator listing of OEM specs; official site returned 403", "web page read")
src("MKT-065", "web_page", "Euler Motors HiLoad EV vs Piaggio Ape E Xtra FX comparison", "TrucksDekho (CarDekho)", "", "2026",
    "https://trucks.cardekho.com/en/compare/euler-hi-load-and-piaggio-ape-e-xtra-fx", "", "India", "e-3W specs; real-world range claim", "km; kg; kW",
    "low", "Aggregator; 'real-world' figure is OEM-sourced claim not a test", "web page read")
src("MKT-066", "web_page", "How far can the 3 wheeler electric cargo vehicles go on one charge?", "Altigreen (blog)", "", "2023-04-26",
    "https://altigreen.com/blog-3/how-far-can-the-3-wheeler-electric-cargo-vehicles-go-on-one-charge", "", "India", "e-3W specs (competitors)", "kWh; km; kg",
    "low", "Competitor-written blog; 2023 model years", "web page read")
src("MKT-067", "government_report", "HVT059 Final Report (Appendix N: Market assessment of e-LCVs and e-3Ws)", "High Volume Transport Applied Research (UK FCDO-funded)", "", "2025-01-16",
    "https://transport-links.com/wp-content/uploads/2025/01/HVT059_Final-Report_.pdf", "", "India", "e-3W specs table", "kWh; km; kg",
    "medium", "Donor-funded research; table compiled from OEM websites", "PDF excerpt read (Table 6-11)")
src("MKT-068", "web_page", "India's Top 5 Fast-Charging Electric Three-Wheelers", "CMV360", "", "2024-01-22",
    "https://www.cmv360.com/articles/indias-top-5-fast-charging-electric-three-wheelers", "", "India", "e-3W specs; price", "kWh; km; kg; INR",
    "low", "Aggregator article", "web page read")
src("MKT-069", "web_page", "Piaggio Ape Xtra LDX price, mileage, loading capacity", "TrucksDekho (CarDekho)", "", "2026-12",
    "https://trucks.cardekho.com/en/trucks/piaggio/ape-xtra-ldx-bs6", "", "India", "ICE cargo 3W fuel economy", "km/l; km/kg; kg; INR",
    "low", "Aggregator; page shows both 22 km/kg and '45+ km/kg' for CNG", "web page read")
src("MKT-070", "news", "Ground report: Piaggio Ape Xtra LDX CNG customer", "TrucksDekho (CarDekho)", "", "2025-06-08",
    "https://trucks.cardekho.com/en/news/detail/ground-report-what-does-a-piaggio-ape-xtra-ldx-customer-have-to-say-about-this-cng-3-wheeler-2996.html", "", "Rajasthan (NCR)", "ICE 3W real-world fuel economy", "km/kg; km/day",
    "low", "Single owner interview", "web page read")
src("MKT-071", "peer_reviewed_paper", "Evaluating the impact of ambient temperature on energy consumption rate of electric two-wheeler using real-world driving data", "Kumaresan N; Rammohan A", "Heliyon", "2024-12",
    "https://pmc.ncbi.nlm.nih.gov/articles/PMC11648223/", "10.1016/j.heliyon.2024.e40803", "India", "e-2W energy consumption; temperature", "kWh/km; km",
    "medium", "Peer reviewed, open access; bench rig replaying one 900 s real-world cycle; single vehicle spec (Ather-450X-like)", "DOI resolved on Crossref; full text read (PMC)")
src("MKT-072", "peer_reviewed_paper", "Electrifying passenger road transport in India requires near-term electricity grid decarbonisation", "Abdul-Manan AFN; Gordillo Zavaleta V; Agarwal AK; Kalghatgi G; Amer AA", "Nature Communications", "2022-04-19",
    "https://pmc.ncbi.nlm.nih.gov/articles/PMC9018792/", "10.1038/s41467-022-29620-x", "India", "e-2W energy; ICE 2W fuel use; LCA", "Wh/km; L/100 km",
    "high", "High-impact peer review; e-2W values are type-approval/manufacturer data for FY2018/19 models", "DOI resolved (Crossref + doi.org); full text read (PMC)")
src("MKT-073", "peer_reviewed_paper", "Study on real-world performance of electric two-wheelers and three-wheelers under heterogeneous traffic conditions: a case study in West Bengal State, India", "Majumdar D; Dutta A; Jash T", "Clean Technologies and Environmental Policy", "2022-05-03",
    "https://link.springer.com/article/10.1007/s10098-022-02324-y", "10.1007/s10098-022-02324-y", "West Bengal", "e-2W; e-3W; real-world energy", "Wh/pkm",
    "medium", "Peer reviewed; mostly low-speed (25 km/h) vehicles; per passenger-km basis", "DOI resolved on Crossref; abstract read (paywalled)")
src("MKT-074", "peer_reviewed_paper", "Real-world emission and impact of three wheeler electric auto-rickshaw in India", "Bagul TR; Kumar R; Kumar R", "Environmental Science and Pollution Research", "2021-07-15",
    "https://doi.org/10.1007/s11356-021-14805-6", "10.1007/s11356-021-14805-6", "India", "e-3W real-world driving pattern", "",
    "medium", "Peer reviewed; only partial abstract seen", "DOI resolved on Crossref; abstract snippet only")
src("MKT-075", "peer_reviewed_paper", "Dark stores in the City of Light: Geographical and transportation impacts of 'quick commerce' in Paris", "Buldeo Rai H; Mariquivoi J; Schorung M; Dablanc L", "Research in Transportation Economics", "2023-09",
    "https://doi.org/10.1016/j.retrec.2023.101333", "10.1016/j.retrec.2023.101333", "Paris", "quick commerce; dark stores; international comparison", "",
    "medium", "Peer reviewed; content not read", "DOI resolved on Crossref; metadata only")
src("MKT-076", "peer_reviewed_paper", "Should India Move toward Vehicle Electrification? Assessing Life-Cycle Greenhouse Gas and Criteria Air Pollutant Emissions of Alternative and Conventional Fuel Vehicles in India", "Peshin T; Sengupta S; Azevedo IML", "Environmental Science & Technology", "2022-06-13",
    "https://doi.org/10.1021/acs.est.1c07718", "10.1021/acs.est.1c07718", "India", "LCA 2W/3W", "",
    "high", "Peer reviewed; content not read", "DOI resolved on Crossref; metadata only")
src("MKT-077", "preprint", "The Role of Food Delivery Apps in Transforming Urban Eating Patterns: A Comprehensive Behavioral and Mathematical Analysis of Swiggy and Zomato Ecosystems", "Hungund S", "medRxiv", "2025-11-13",
    "https://www.medrxiv.org/content/10.1101/2025.11.11.25340043v1.full", "10.1101/2025.11.11.25340043", "India", "hourly order distribution; weekend effect", "% of daily orders",
    "low", "Not peer reviewed; single author; hourly shares derived from 'publicly available secondary sources' with unclear provenance; misquotes Swiggy km figure", "DOI resolved on Crossref; full text excerpts read")
src("MKT-078", "preprint", "Deciphering Delivery Mobility: A City-Scale, Path-Reconstructed Trajectory Dataset of Instant Delivery Riders", "Zhang C; Xiao Z", "arXiv", "2025-07",
    "https://arxiv.org/abs/2507.11584", "10.48550/arxiv.2507.11584", "Beijing", "instant delivery trajectories; international comparison", "orders; couriers",
    "medium", "Preprint; Ele.me platform data Feb 2020 (COVID period)", "DataCite DOI resolved; abstract read")
src("MKT-079", "peer_reviewed_paper", "Electric two-wheeler adoption in India - A discrete choice analysis of motivators and barriers affecting the potential electric two-wheeler buyers", "Bhat FA; Verma A", "Transport Policy", "2024-06",
    "https://doi.org/10.1016/j.tranpol.2024.05.004", "10.1016/j.tranpol.2024.05.004", "India", "e-2W adoption (context)", "",
    "high", "Peer reviewed; content not read; private buyers not delivery", "DOI resolved on Crossref; metadata only")
src("MKT-080", "peer_reviewed_paper", "Efficiency of light electric vehicles in last mile deliveries - Szczecin case study", "Iwan S; Nurnberg M; Jedlinski M; Kijewska K", "Sustainable Cities and Society", "2021-11",
    "https://doi.org/10.1016/j.scs.2021.103167", "10.1016/j.scs.2021.103167", "Szczecin (Poland)", "LEV last-mile (international context)", "",
    "medium", "Peer reviewed; content not read", "DOI resolved on Crossref; metadata only")
src("MKT-081", "news", "Rs 34 an hour? We did a 'shocking' reality check for Blinkit CEO (citing Indian Express field test)", "Financial Express", "Financial Express", "2026-01-15",
    "https://www.financialexpress.com/business/news/rs-34-an-hour-we-did-a-shocking-reality-check-for-blinkit-ceo-albinder-dhindsa/4108095", "", "India", "deliveries; km; hours (anecdotal)", "deliveries; km; h",
    "low", "Single reporter's 3-day trial", "web page read")
src("MKT-082", "news", "How much does a gig worker really earn?", "Mint", "Livemint", "2026-01-07",
    "https://www.livemint.com/economy/india-gig-workers-zomato-swiggy-earnings-real-pay-social-security-11767694201605.html", "", "India", "orders per hour (anecdotal dashboards)", "orders; h",
    "low", "Two individual rider dashboards", "web page read")
src("MKT-083", "industry_report", "Industry Report (e-commerce) prepared by Redseer for Meesho IPO", "Redseer for Meesho", "Offer document", "2025-11-26",
    "https://investor.meesho.com/investor-web/_next/docs/ipo/industry-report-e-com.pdf", "", "India", "e-commerce shipments", "billion shipments",
    "medium", "Consultancy estimate; definition includes forward+reverse shipments", "PDF excerpt read")
src("MKT-084", "web_page", "Best Electric Three Wheelers for Last Mile Delivery India 2026", "EVBlogs", "", "2026-06-01",
    "https://www.evblogs.in/electric-vehicle/best-electric-three-wheelers-for-last-mile-delivery-india-2026", "", "India", "e-3W specs (secondary)", "kWh; km; kg",
    "low", "Blog with inconsistent figures; used only to document disagreement", "web page read")
write("registry/sources_MKT.csv", REG_H, S)

# ---------------------------------------------------------------- data files
DH = ["parameter", "vehicle_or_entity", "value", "low", "high", "unit", "value_type", "geography", "year", "source_id", "notes"]

M = []  # market size, workforce, platform throughput
def m(*r): M.append(list(r))
m("gig_workers_total", "India gig workforce", "6.8", "", "", "million workers", "modelled_estimate", "India", "2019-20", "MKT-001", "NITI indirect estimate; 2.4% of non-farm workforce")
m("gig_workers_total", "India gig workforce", "7.7", "", "", "million workers", "modelled_estimate", "India", "2020-21", "MKT-001", "NITI projection (Table 14 marks 2020-21 as projected); 2.6% of non-agri workforce")
m("gig_workers_total", "India gig workforce", "12.7", "", "", "million workers", "modelled_estimate", "India", "2024-25", "MKT-001", "NITI Table 14 projection for 2024-25 (1.27 crore)")
m("gig_workers_total", "India gig workforce", "23.5", "", "", "million workers", "modelled_estimate", "India", "2029-30", "MKT-001", "NITI projection; 6.7% of non-agri workforce")
m("gig_workers_total", "India gig workforce", "12", "", "", "million workers", "official_statistic", "India", "2024-25", "MKT-002", "Economic Survey 2025-26 via secondary summary; close to NITI's own 2022 projection (12.7 M), so may not be an independent count")
m("platform_delivery_partners_monthly_avg", "Swiggy", "243496", "", "", "delivery partners", "official_statistic", "India", "FY2022", "MKT-007", "Company KPI in RHP: avg monthly transacting delivery partners")
m("platform_delivery_partners_monthly_avg", "Swiggy", "322819", "", "", "delivery partners", "official_statistic", "India", "FY2023", "MKT-007", "Company KPI")
m("platform_delivery_partners_monthly_avg", "Swiggy", "392589", "", "", "delivery partners", "official_statistic", "India", "FY2024", "MKT-007", "Company KPI")
m("platform_delivery_partners_monthly_avg", "Swiggy", "691000", "", "", "delivery partners", "official_statistic", "India", "Q2 FY2026", "MKT-003", "Reported as 691 ('000)")
m("platform_delivery_partners_monthly_avg", "Swiggy", "649000", "", "", "delivery partners", "official_statistic", "India", "FY2026", "MKT-005", "Annual report: avg 6.49 lakh monthly transacting delivery partners; >1,000 million orders delivered")
m("platform_delivery_partners_monthly_avg", "Blinkit", "340000", "", "", "delivery partners", "official_statistic", "India", "FY2026", "MKT-006", "Avg monthly active delivery partners (67k FY24, 141k FY25)")
m("platform_delivery_partners_total", "Zomato", "1500000", "", "", "delivery partners", "news_reported", "India", "2024", "MKT-029", "CEO statement: 1.5 M partners in 2024")
m("platform_delivery_partners_monthly_active", "Eternal (Zomato+Blinkit)", "1200000", "", "", "delivery partners", "news_reported", "India", "2026", "MKT-034", "Eternal CSO quoted: ~12 lakh monthly active across Zomato and Blinkit")
m("avg_delivery_charge_paid_per_order", "Swiggy", "56.01", "", "", "INR/order", "official_statistic", "India", "FY2024", "MKT-007", "Avg delivery charges paid to delivery partners per order; 58.27 in Q1 FY25")
m("qc_orders_annual", "Blinkit", "917", "", "", "million orders", "official_statistic", "India", "FY2026", "MKT-006", "203 M FY24; 424 M FY25")
m("qc_orders_annual", "Zepto", "640.2", "", "", "million orders", "news_reported", "India", "FY2026", "MKT-041", "Press compilation; Zepto unlisted (DRHP)")
m("qc_orders_annual", "Swiggy Instamart", "412", "", "", "million orders", "official_statistic", "India", "FY2026", "MKT-005", "+44.4% YoY")
m("qc_orders_quarterly", "Blinkit", "398.9", "", "", "million orders", "news_reported", "India", "Q2 FY2027 (Jul-Sep 2026)", "MKT-042", "Secondary citing Eternal Q2 FY27; ~4.34 M/day")
m("qc_orders_quarterly", "Swiggy Instamart", "112.6", "", "", "million orders", "official_statistic", "India", "Q4 FY2026", "MKT-004", "")
m("qc_orders_per_dark_store_per_day", "Swiggy Instamart", "1093", "", "", "orders/store/day", "official_statistic", "India", "Q4 FY2026", "MKT-004", "Based on active darkstore-days; was 1,260 in Q2 FY25 and 985 in Q1 FY26")
m("qc_orders_per_dark_store_per_day", "Swiggy Instamart", "1260", "", "", "orders/store/day", "official_statistic", "India", "Q2 FY2025", "MKT-003", "")
m("qc_orders_per_dark_store_per_day", "Zepto", "2140", "", "", "orders/store/day", "news_reported", "India", "Jan-Mar 2026", "MKT-039", "Tracker citing Zepto DRHP; Blinkit 1,425 same period per tracker (not a company figure)")
m("qc_nov_per_store_per_day", "Blinkit", "756000", "", "", "INR/store/day", "official_statistic", "India", "FY2026", "MKT-006", "672k FY24; 766k FY25")
m("qc_dark_stores", "Blinkit", "2243", "", "", "stores", "official_statistic", "India", "2026-03", "MKT-006", "526 Mar-24; 1,301 Mar-25; target ~3,000 by Mar-27")
m("qc_dark_stores", "Blinkit", "2751", "", "", "stores", "news_reported", "India", "2026-09", "MKT-042", "Secondary citing Eternal Q2 FY27")
m("qc_dark_stores", "Swiggy Instamart", "1143", "", "", "stores", "official_statistic", "India", "2026-03", "MKT-004", "129 cities; 4.81 M sq ft")
m("qc_dark_stores", "Swiggy Instamart", "1240", "", "", "stores", "news_reported", "India", "2026-09", "MKT-042", "Secondary citing Swiggy Q2 FY27")
m("qc_dark_stores", "Zepto", "1139", "", "", "stores", "news_reported", "India", "2026-03", "MKT-041", "From DRHP via press")
m("qc_dark_stores", "Flipkart Minutes", "1000", "", "", "stores", "news_reported", "India", "2026-06", "MKT-042", "Company statement reported via TechCrunch")
m("qc_dark_store_avg_size", "Swiggy Instamart", "4168", "", "", "sq ft/store", "official_statistic", "India", "Q2 FY2026", "MKT-003", "Megapods increasing average size")
m("qc_delivery_radius", "Blinkit", "3", "", "", "km", "official_statistic", "India", "FY2026", "MKT-006", "'typically within a 3 km radius from the customer' (descriptive, not a measured average)")
m("dark_stores_city", "Bengaluru", "735", "", "", "stores", "news_reported", "Bengaluru", "2026-08", "MKT-037", "CLSA: 5 platforms (Blinkit 180, Zepto 177, Instamart 143, Flipkart Minutes 119, BigBasket 116); largest city")
m("dark_stores_city", "Bengaluru", "629", "", "", "stores", "news_reported", "Bengaluru", "2026-07", "MKT-040", "QuickCommerceMap: same 5 platforms; 86.8% of Karnataka's 725")
m("dark_stores_city", "Bengaluru", "926", "", "", "stores", "news_reported", "Bengaluru", "2026-10", "MKT-039", "Darkstoretracker: 6 platforms incl. Amazon Now; JioMart 196 counted separately")
m("dark_stores_city", "Bengaluru", "1347", "", "", "stores", "news_reported", "Bengaluru", "2026-12-04", "MKT-038", "Rewalto: 7 apps incl. JioMart 194, DMart 11; 10% of India's 13,864")
m("gig_workers_city", "Bengaluru", "200000", "", "", "workers", "news_reported", "Bengaluru", "2025", "MKT-036", "PLACEHOLDER-REPLACED-BELOW")
M[-1] = ["gig_workers_city", "Bengaluru", "200000", "", "", "workers", "news_reported", "Bengaluru", "2025", "MKT-002", "NOT VERIFIED AT PRIMARY: ~2 lakh figure cited from Karnataka gig-worker bill coverage (The Hindu) via secondary blogs; treat as order-of-magnitude"]
M.pop()  # drop: source chain too weak to register; recorded as gap in notes instead
m("ecommerce_shipments_annual", "India e-commerce (excl. grocery)", "", "4.9", "5.3", "billion shipments", "modelled_estimate", "India", "FY2025", "MKT-022", "Redseer for Shadowfax; delivered + RTO + reverse")
m("ecommerce_shipments_annual", "India e-commerce", "", "4.8", "5.5", "billion shipments", "modelled_estimate", "India", "FY2025", "MKT-021", "Redseer Express Logistics; ~4.4 bn in FY2024")
m("ecommerce_shipments_annual", "India e-commerce", "", "6.8", "7.4", "billion shipments", "modelled_estimate", "India", "FY2025", "MKT-083", "Redseer for Meesho; forward + reverse; CONFLICTS with other Redseer totals, no reconciliation published")
m("qc_shipments_annual", "India quick commerce", "", "1.1", "1.3", "billion shipments", "modelled_estimate", "India", "FY2025", "MKT-022", "Redseer; CAGR 29-44% to FY2030")
m("qc_gmv", "India quick commerce", "13", "", "", "USD billion", "modelled_estimate", "India", "FY2026", "MKT-023", "Redseer-Google; ~0.4 bn FY22; projected 70-90 bn FY31")
m("qc_gmv", "India quick commerce", "", "10", "11", "USD billion", "modelled_estimate", "India", "CY2025", "MKT-024", "Bain; 16-17% of e-retail GMV; 65-70 bn by 2030")
m("qc_gmv", "India quick commerce", "6.2", "", "", "USD billion", "modelled_estimate", "India", "FY2025", "MKT-022", "Redseer (INR figure in source text is garbled: '53 trillion')")
m("food_delivery_market", "India online food delivery", "", "8.8", "9.4", "USD billion", "modelled_estimate", "India", "FY2025", "MKT-022", "INR 750-800 bn; CAGR 17-22% to FY2030")
m("food_delivery_market", "India online food delivery", "9.3", "", "", "USD billion", "modelled_estimate", "India", "FY2026", "MKT-023", "Gross order value; hyperlocal total US$29-30 bn")
write("data/secondary/MKT_market_size.csv", DH, M)

E = []  # EV sales/registrations and delivery-fleet EV share
def e(*r): E.append(list(r))
e("e2w_registrations_annual", "India registered e-2W", "1203223", "", "", "units", "official_statistic", "India", "FY2025", "MKT-008", "JMK from Vahan (1,434 RTOs); penetration 5.97%")
e("e2w_registrations_annual", "India high-speed e-2W", "1209772", "", "", "units", "official_statistic", "India", "FY2025", "MKT-010", "EVreporter from Vahan (1,378 RTOs) + Telangana; excludes low-speed")
e("e2w_registrations_annual", "India e-2W", "1210872", "", "", "units", "official_statistic", "India", "FY2025", "MKT-013", "vehiclestats from Vahan; 6.2% electric share of 2W")
e("e2w_registrations_annual", "India e-2W", "1142107", "", "", "units", "official_statistic", "India", "CY2024", "MKT-011", "Centre's VAHAN release; 10,91,113 in 2025 to 27 Nov")
e("e2w_sales_annual", "India e-2W", "1300000", "", "", "units", "news_reported", "India", "CY2024", "MKT-014", "IEA citing trade press; ~6% of 2W market; CONFLICTS with Vahan 1.14 M for CY2024")
e("e2w_sales_annual", "India e-2W", "1300000", "", "", "units", "official_statistic", "India", "CY2025", "MKT-015", "ICCT; of ~21 M 2W sold (~6%)")
e("e2w_sales_growth", "India e-2W", "21", "", "", "% YoY", "official_statistic", "India", "FY2026", "MKT-009", "JMK; e-2W 57.8% of >2.5 M EVs")
e("e3w_registrations_annual", "India e-3W (passenger+cargo)", "702799", "", "", "units", "official_statistic", "India", "FY2025", "MKT-008", "Includes e-rickshaws; E3W(Goods) 4.06% and e-rickshaw-with-cart 9.27% shares")
e("e3w_passenger_registrations", "India e-3W passenger", "609762", "", "", "units", "official_statistic", "India", "FY2025", "MKT-008", "")
e("e3w_cargo_growth", "India e-3W cargo", "26", "", "", "% YoY", "official_statistic", "India", "FY2025", "MKT-008", "JMK press note")
e("e_cart_registrations", "India low-speed e-cart", "65060", "", "", "units", "official_statistic", "India", "FY2025", "MKT-010", "")
e("e3w_penetration", "India 3W", "55.61", "", "", "% of 3W sales", "official_statistic", "India", "FY2025", "MKT-008", "vehiclestats gives 55.6%")
e("e3w_cargo_sales_penetration", "India 3W cargo", "53", "", "", "% of sales", "modelled_estimate", "India", "2024", "MKT-017", "Prosus own analysis of Vahan; on-road stock share ~22%")
e("e2w_stock_share", "India 2W on road", "1", "", "", "% of stock", "modelled_estimate", "India", "2024", "MKT-017", "Prosus, assumes 15-year life")
e("ev_registrations_state", "Karnataka all EVs", "173624", "", "", "units", "official_statistic", "Karnataka", "FY2025", "MKT-010", "3rd largest state; 85.4% e-2W")
e("e2w_registrations_state", "Karnataka e-2W", "148304", "", "", "units", "official_statistic", "Karnataka", "FY2025", "MKT-010", "2nd highest e-2W state")
e("e2w_penetration_state", "Karnataka 2W", "11.3", "", "", "% of 2W sales", "official_statistic", "Karnataka", "FY2025", "MKT-010", "vs ~6% nationally")
e("ev_registrations_state", "Karnataka all EVs", "177646", "", "", "units", "official_statistic", "Karnataka", "CY2024", "MKT-011", "Centre VAHAN data; 1,69,704 in 2025 to 27 Nov")
e("ev_registrations_state", "Karnataka all EVs", "303000", "", "", "units", "official_statistic", "Karnataka", "Dec 2025-Nov 2026", "MKT-012", "14.0% of all registrations; +51.3%")
e("e2w_penetration_state_month", "Karnataka 2W", "13.5", "", "", "% of 2W registrations", "official_statistic", "Karnataka", "2026-11", "MKT-012", "23,130 e-2W; e-3W share 16.8%")
e("ev_registrations_district", "Bengaluru (district)", "100150", "", "", "units", "official_statistic", "Bengaluru", "CY2024", "MKT-011", "7,354 in 2020; 91,693 in 2025 to 27 Nov; all EV classes")
e("e2w_fleet_city", "Bengaluru e-2W (all uses)", "43778", "", "", "vehicles", "survey_derived", "Bengaluru", "c.2021-22", "MKT-036", "CUTS table; of which 2,169 e-2W used for delivery; e-3W 14,392")
e("e2w_sales_global", "Global e-2W", "9.9", "", "", "million units", "official_statistic", "Global", "CY2025", "MKT-015", "8.4 M in 2024; China 73% and India 13% of e-2W sales")
e("e2w_sales_share", "China 2W", "55.6", "", "", "% of 2W sales", "official_statistic", "China", "CY2025", "MKT-015", "51.1% in 2024; India ~6%")
e("e23w_sales_share", "Global 2/3W", "15", "", "", "% of sales", "official_statistic", "Global", "CY2024", "MKT-014", "10 M electric 2/3W sold; >9% of global fleet electric")
e("delivery_fleet_ev_share", "Eternal delivery partners", "", "12", "13", "% of delivery partners", "news_reported", "India", "2025-12", "MKT-034", "Company assessment vs 6-7% in overall 2W market")
e("delivery_fleet_ev_partners", "Eternal delivery partners", "63435", "", "", "monthly active EV partners", "official_statistic", "India", "2026-03", "MKT-034", "From Eternal FY26 annual report as quoted; +70% YoY")
e("delivery_fleet_ev_share", "Swiggy fleet", "", "10", "12", "% of fleet", "news_reported", "India", "2025-08", "MKT-034", "AGM statement; ~10 M EV km/month")
e("delivery_fleet_petrol_share", "Flipkart delivery partners (survey n>6,000)", "94", "", "", "% relying on petrol 2W", "survey_derived", "India", "2026-03", "MKT-034", "46% willing to switch; barriers: upfront cost 26.6%, availability 22.8%, charging 14%")
e("delivery_fleet_ev_share", "Yulu at dark stores in its areas", "35", "", "", "% of riders at dark store", "news_reported", "India", "2025", "MKT-031", "Company claim ('over 35%'); Mint: Yulu powers ~1/3 of QC deliveries in Bengaluru and Mumbai (company claim, MKT-032)")
write("data/secondary/MKT_ev_registrations_fleet.csv", DH, E)

D = []  # demand patterns
def d(*r): D.append(list(r))
d("dinner_vs_lunch_orders", "Swiggy food delivery", "32", "", "", "% more dinner than lunch orders", "official_statistic", "India", "2025", "MKT-025", "Company recap, data 1 Jan-30 Nov 2025")
d("dinner_vs_lunch_orders", "Swiggy food delivery", "29", "", "", "% more dinner than lunch orders", "official_statistic", "India", "2024", "MKT-026", "215 M dinner orders in 2024 (to 22 Nov)")
d("peak_minute", "Zomato food delivery", "20:25", "", "", "clock time", "news_reported", "India", "2025", "MKT-027", "'Hungriest minute': 18.72 lakh orders placed at 8:25 PM across the year (aggregate), 8:22-8:24 PM similar")
d("order_share_by_daypart", "Food delivery (Swiggy/Zomato) 9-11 AM", "8.4", "", "", "% of daily orders", "modelled_estimate", "India", "2024", "MKT-077", "LOW RELIABILITY preprint; provenance unclear")
d("order_share_by_daypart", "Food delivery 12-2 PM", "32.7", "", "", "% of daily orders", "modelled_estimate", "India", "2024", "MKT-077", "LOW RELIABILITY preprint")
d("order_share_by_daypart", "Food delivery 7-10 PM", "41.8", "", "", "% of daily orders", "modelled_estimate", "India", "2024", "MKT-077", "LOW RELIABILITY preprint; note 41.8/32.7 = 1.28, consistent with Swiggy's 29% dinner>lunch")
d("order_share_by_daypart", "Food delivery 11 PM-2 AM", "11.2", "", "", "% of daily orders", "modelled_estimate", "India", "2024", "MKT-077", "LOW RELIABILITY preprint")
d("order_share_by_daypart", "Food delivery 3-8 AM", "5.9", "", "", "% of daily orders", "modelled_estimate", "India", "2024", "MKT-077", "LOW RELIABILITY preprint; shares as given sum to 100% only with gaps between bands")
d("weekend_uplift", "Food delivery Sat-Sun", "42", "", "", "% higher order volume", "modelled_estimate", "India", "2024", "MKT-077", "LOW RELIABILITY preprint; no primary platform disclosure found")
d("delivery_distance_per_order", "Quick commerce", "", "2", "3", "km/order", "news_reported", "India", "2024", "MKT-030", "Morgan Stanley via ET; delivery time 10-15 min")
d("delivery_distance_per_order", "Food delivery", "", "5", "7", "km/order", "news_reported", "India", "2024", "MKT-030", "Morgan Stanley via ET; delivery time 30-40 min")
d("orders_per_partner_per_month", "Quick commerce partner", "533", "", "", "orders/month", "news_reported", "India", "2024", "MKT-030", "Morgan Stanley via ET")
d("orders_per_partner_per_month", "Food delivery partner", "411", "", "", "orders/month", "news_reported", "India", "2024", "MKT-030", "Morgan Stanley via ET")
d("orders_per_partner_per_year", "Swiggy delivery partner", "2036", "", "", "orders per avg monthly transacting partner per year", "official_statistic", "India", "FY2022", "MKT-007", "Declining: 1,999 FY23; 1,919 FY24; 463 in Q1 FY25")
d("orders_per_partner_per_year", "Swiggy delivery partner", "1919", "", "", "orders per avg monthly transacting partner per year", "official_statistic", "India", "FY2024", "MKT-007", "~160/month")
d("daily_distance", "Food delivery worker (active)", "94.9", "", "", "km/day", "survey_derived", "India (28 cities)", "2022", "MKT-018", "NCAER n=924; inactive 63.9 km")
d("daily_distance", "Food delivery worker, long shift (11 h)", "118", "", "", "km/day", "survey_derived", "India (28 cities)", "2022", "MKT-018", "Tier-1 cities 114 km")
d("daily_distance", "Food delivery worker, short shift (5 h)", "59", "", "", "km/day", "survey_derived", "India (28 cities)", "2022", "MKT-018", "Tier-1 cities 56.5 km")
d("work_zone_radius", "Food delivery worker (active)", "12.1", "", "", "km", "survey_derived", "India (28 cities)", "2022", "MKT-018", "Tier-1 long-shift 14 km")
d("daily_distance_modal_bin", "Delivery persons (n=5,082, 8 cities incl. Bengaluru)", "", "101", "150", "km/day", "survey_derived", "India", "2022-23", "MKT-019", "50.7% of respondents in this bin; 42.8% wait ~1 h/day idle")
d("daily_distance", "e-2W used for delivery (Delhi pilot)", "100", "", "", "km/day", "survey_derived", "Delhi", "2021-22", "MKT-016", "'average reported utilisation'; daily fuel ~INR 170 petrol vs INR 9 electricity")
d("daily_distance", "Delivery 2W duty cycle", "70", "", "", "km/day", "assumed_in_source", "Delhi", "2022", "MKT-016", "RMI: 2W ~70 km and 3W ~120 km per day")
d("daily_distance", "Delivery 3W duty cycle", "120", "", "", "km/day", "assumed_in_source", "Delhi", "2022", "MKT-016", "")
d("daily_distance", "Delivery rider (petrol)", "", "80", "100", "km/day", "news_reported", "India", "2026", "MKT-035", "Zypp CEO; petrol >INR 450/day fuel vs e-2W rental INR 200-250/day")
d("daily_distance", "Yulu DeX rider", "", "70", "80", "km/day", "news_reported", "India", "2026", "MKT-033", "Or 7-8 h/day; as-is startup submission")
d("orders_per_rider_per_day", "Yulu DeX quick-commerce rider", "25", "", "", "orders/day", "news_reported", "India", "2025", "MKT-031", "'many do 25+'; top riders 40+ on peak days (company claim)")
d("orders_per_rider_per_day", "Bengaluru Blinkit rider on Yulu (anecdote)", "36", "", "", "orders/day", "news_reported", "Bengaluru", "2025", "MKT-032", "Self-set target; a petrol-bike colleague did 52 in a day")
d("earnings_per_hour", "Zomato delivery partner", "102", "", "", "INR/h (logged-in, excl. tips)", "official_statistic", "India", "2025", "MKT-028", "92 in 2024")
d("working_days_per_year", "Zomato average partner", "38", "", "", "days/year", "official_statistic", "India", "2025", "MKT-028", "~7 h per working day; 2.3% worked >250 days")
d("working_days_per_year", "Zomato average partner", "46", "", "", "days/year", "official_statistic", "India", "2024", "MKT-029", "7 h average daily login")
d("orders_per_active_hour", "One Zomato partner dashboard", "2.76", "", "", "orders/active hour", "news_reported", "India", "2025-12", "MKT-082", "Derived by us: 345 orders / 124.9 active h; anecdotal n=1")
d("km_per_delivery", "Reporter field test (Swiggy/Zomato/Blinkit)", "4.6", "", "", "km/delivery", "news_reported", "India", "2026-01", "MKT-081", "Derived by us: 105 km / 23 deliveries over 3 days, 15+ h; anecdotal")
d("annual_partner_km", "Swiggy delivery partners", "24", "", "", "billion km", "official_statistic", "India", "2025", "MKT-025", "As printed in Swiggy PR; Business Standard reports 1.24 billion km for the same release -- likely typo; unresolved")
d("annual_partner_km", "Swiggy delivery partners", "1.24", "", "", "billion km", "news_reported", "India", "2025", "MKT-025", "Business Standard reading of same release; see conflict")
d("annual_partner_km", "Swiggy delivery partners", "96", "", "", "billion km", "official_statistic", "India", "2024", "MKT-026", "As printed; preprint MKT-077 quotes 1.96 bn km for same report; implausible magnitude, unresolved")
d("urban_2w_trip", "Generic urban 2W trip (not delivery)", "7", "", "", "km/trip", "assumed_in_source", "India", "c.2019", "MKT-072", "Average speed 25 km/h cited from other studies")
write("data/secondary/MKT_demand_patterns.csv", DH, D)

V = []  # vehicle specs
def v(*r): V.append(list(r))
mc, me, sv = "manufacturer_claimed", "experimentally_measured", "survey_derived"
# --- e-2W
for kwh, rng, ts, price in [("2.3", "114", "68", "94434"), ("3.1", "123", "82", "100000"), ("3.5", "145", "82", "108993"), ("4.7", "175", "82", "117642"), ("5.3", "212", "82", "158834")]:
    v("battery_capacity", f"TVS iQube {kwh} kWh", kwh, "", "", "kWh", mc, "India", "2026", "MKT-053", "Installed capacity")
    v("range_idc", f"TVS iQube {kwh} kWh", rng, "", "", "km", mc, "India", "2026", "MKT-053", "IDC")
    v("top_speed", f"TVS iQube {kwh} kWh", ts, "", "", "km/h", mc, "India", "2026", "MKT-053", "")
    v("price_ex_showroom", f"TVS iQube {kwh} kWh", price, "", "", "INR", mc, "India", "2026", "MKT-053", "'Starting from' price shown on site; city/subsidy basis not stated")
v("range_real_world", "TVS iQube S (3.04 kWh, 2022)", "107.2", "", "", "km", me, "Mumbai", "2022", "MKT-043", "Eco mode run-to-empty; 96 km in Power mode")
v("range_real_world", "TVS iQube S (3.04 kWh, 2022)", "114.76", "", "", "km", me, "India", "2022", "MKT-047", "ZigWheels drain test")
v("range_real_world", "TVS iQube S (3.04 kWh, 2022)", "101", "", "", "km", me, "India", "2022", "MKT-048", "Mixed Eco+Sport; claimed 145 km at the time")
v("battery_capacity", "Ather Rizta (top variant)", "3.5", "", "", "kWh", mc, "India", "2025-09", "MKT-054", "Spec sheet: 2.7/2.9/3.5 kWh")
v("battery_capacity", "Ather Rizta (top variant)", "3.7", "", "", "kWh", mc, "India", "2025-08", "MKT-055", "Brochure: 2.7/2.9/3.7 kWh -- conflicts with spec sheet")
v("range_idc", "Ather Rizta (top variant)", "161", "", "", "km", mc, "India", "2025-09", "MKT-054", "123 km for 2.9 kWh")
v("range_idc", "Ather Rizta (top variant)", "159", "", "", "km", mc, "India", "2025-08", "MKT-055", "Brochure figure")
v("range_truerange_eco", "Ather Rizta (2.9 / top)", "", "100", "125", "km", mc, "India", "2025", "MKT-054", "Manufacturer 'SmartEco/TrueRange' real-world estimate")
v("top_speed", "Ather Rizta", "80", "", "", "km/h", mc, "India", "2025", "MKT-054", "Peak power 4.3 kW")
v("range_idc", "Ather 450X Gen 3 (3.7 kWh)", "146", "", "", "km", mc, "India", "2022", "MKT-048", "Company-claimed range per Overdrive; TrueRange claim 105 km (MKT-045)")
v("range_real_world", "Ather 450X Gen 3 (3.7 kWh)", "115.5", "", "", "km", me, "India", "2022", "MKT-045", "Eco; 98.2 km in Sport")
v("range_real_world", "Ather 450X Gen 3 (3.7 kWh)", "142", "", "", "km", me, "India", "2022", "MKT-047", "ZigWheels, 75 kg rider")
v("range_real_world", "Ather 450X Gen 3 (3.7 kWh)", "109", "", "", "km", me, "India", "2022", "MKT-048", "Mixed Eco+Sport; calculated Eco 121, Sport 98")
v("range_real_world", "Ather 450X Gen 2 (2.9 kWh)", "80.1", "", "", "km", me, "India", "2021", "MKT-043", "PLACEHOLDER")
V[-1] = ["range_real_world", "Ather 450X Gen 2 (2.9 kWh)", "80.1", "", "", "km", me, "India", "2021", "MKT-045", "Autocar 2021 road test: Eco 80.1 km, Warp 50.9 km; Autocar Gen 2 Sport 74 km (MKT-045); ZigWheels 91.4 km (MKT-047)"]
v("energy_consumption", "Ather-450X-class e-2W (3.7 kWh, 112 kg + 88 kg payload)", "23.7", "23.59", "23.72", "Wh/km", me, "India", "2024", "MKT-071", "Bench rig replaying 900 s real-world cycle (mean 47.5 km/h), 15-40 degC; 23.59 at 15 degC")
v("range_predicted_real_world", "Ather-450X-class e-2W (3.7 kWh)", "114.53", "112.41", "114.84", "km", me, "India", "2024", "MKT-071", "At 25 degC; 112.41 at 15 degC, 114.68 at 40 degC; certified 146 km")
v("battery_capacity", "Ola S1 Pro Gen 1", "3.97", "", "", "kWh", mc, "India", "2022", "MKT-044", "")
v("range_idc", "Ola S1 Pro Gen 1", "181", "", "", "km", mc, "India", "2022", "MKT-048", "Company-claimed; Ola's own real-world claim 120-135 km")
v("range_real_world", "Ola S1 Pro Gen 1", "127", "", "", "km", me, "India", "2022", "MKT-044", "Normal mode; 102 km Sport; range readout dropped 10->0 km abruptly")
v("range_real_world", "Ola S1 Pro Gen 1", "141", "", "", "km", me, "India", "2022", "MKT-047", "ZigWheels")
v("range_real_world", "Ola S1 Pro Gen 1", "104", "", "", "km", me, "India", "2022", "MKT-048", "Mixed Eco+Sport")
v("battery_capacity", "Ola S1 Pro Gen 3 4 kWh", "4", "", "", "kWh", mc, "India", "2026", "MKT-056", "3 kWh variant: IDC 176 km")
v("range_idc", "Ola S1 Pro Gen 3 4 kWh", "242", "", "", "km", mc, "India", "2026", "MKT-056", "")
v("top_speed", "Ola S1 Pro Gen 3 4 kWh", "125", "", "", "km/h", mc, "India", "2026", "MKT-056", "Peak 11 kW")
v("price_ex_showroom", "Ola S1 Pro Gen 3", "130999", "", "", "INR", mc, "India", "2026", "MKT-056", "'Starting at'")
v("battery_capacity", "Bajaj Chetak C2501", "2.5", "", "", "kWh", mc, "India", "2026", "MKT-046", "")
v("range_idc", "Bajaj Chetak C2501", "113", "", "", "km", mc, "India", "2026", "MKT-046", "")
v("range_real_world", "Bajaj Chetak C2501", "86.5", "", "", "km", me, "Mumbai", "2026", "MKT-046", "Sport mode, South Mumbai loop; 77% of IDC")
v("energy_consumption", "Bajaj Chetak C2501", "28.9", "", "", "Wh/km", me, "Mumbai", "2026", "MKT-046", "Converted by us from reported 34.6 km/kWh")
v("price_ex_showroom", "Bajaj Chetak C2501", "105000", "", "", "INR", mc, "Mumbai", "2026", "MKT-046", "Ex-showroom Mumbai before subsidies")
v("range_real_world", "Bajaj Chetak (2.88 kWh, 2022)", "104.5", "", "", "km", me, "Mumbai", "2022", "MKT-043", "Eco; ZigWheels 113.89 km; Overdrive 85 km mixed")
v("range_idc", "Hero VIDA VX2 Plus 4.4 kWh (2x2.2)", "187", "", "", "km", mc, "Nepal/India", "2026", "MKT-057", "Owner manual")
v("range_wmtc", "Hero VIDA VX2 Plus 4.4 kWh", "139", "", "119", "km", mc, "Nepal/India", "2026", "MKT-057", "139 Eco / 119 Ride; WMTC = 74% of IDC")
v("range_real_world_claimed", "Hero VIDA VX2 Plus 4.4 kWh", "140", "", "", "km", mc, "Nepal/India", "2026", "MKT-057", "Manufacturer's stated real-world range = 75% of IDC")
v("range_idc", "Hero VIDA VX2 Go 2.2 kWh", "93", "", "", "km", mc, "Nepal/India", "2026", "MKT-057", "")
v("range_wmtc", "Hero VIDA VX2 Go 2.2 kWh", "68.57", "", "63", "km", mc, "Nepal/India", "2026", "MKT-057", "68.57 Eco / 63 Ride; 74% of IDC")
v("range_real_world_claimed", "Hero VIDA VX2 Go 2.2 kWh", "75", "", "", "km", mc, "Nepal/India", "2026", "MKT-057", "81% of IDC")
v("range_real_world_claimed", "Hero VIDA VX2 Go 3.4 kWh", "100", "", "", "km", mc, "India", "2025", "MKT-058", "'up to'; top speed 70 km/h; effective price INR 1,02,000; BaaS INR 0.90/km")
v("battery_capacity", "Okinawa Dual 100 (delivery scooter)", "3.12", "", "", "kWh", mc, "India", "2026", "MKT-059", "Detachable Li-ion, 60 V")
v("range_claimed", "Okinawa Dual 100", "129", "", "", "km", mc, "India", "2026", "MKT-059", "Eco, 'ideal test conditions'")
v("payload", "Okinawa Dual 100", "150", "", "", "kg", mc, "India", "2026", "MKT-059", "Loading capacity")
v("top_speed", "Okinawa Dual 100", "60", "", "", "km/h", mc, "India", "2026", "MKT-059", "")
v("price_ex_showroom", "Okinawa Dual 100", "119085", "", "", "INR", mc, "India", "2026", "MKT-059", "")
v("cargo_capacity", "Yulu DeX GR (low-speed)", "15", "", "", "kg", mc, "India", "2026", "MKT-060", "Goods carrier capacity")
v("top_speed", "Yulu DeX (low-speed)", "25", "", "", "km/h", mc, "India", "2025", "MKT-031", "Low-speed class, no licence/registration needed")
v("battery_capacity", "Yulu fleet (most bikes)", "1", "", "", "kW (as printed; likely kWh)", "news_reported", "India", "2026", "MKT-033", "Unit as printed on as-is submission; swappable; stations every ~2 km")
v("energy_consumption", "Hero Nyx e5 (low-speed delivery, FY2018/19)", "27", "", "", "Wh/km", mc, "India", "2019", "MKT-072", "1.3 kWh, 50 km, 40 km/h, 77 kg")
v("energy_consumption", "Hero Nyx ER (FY2018/19)", "27", "", "", "Wh/km", mc, "India", "2019", "MKT-072", "2.7 kWh, 100 km, 42 km/h")
v("energy_consumption", "TVS iQube (2.3 kWh, FY2018/19 data)", "30", "", "", "Wh/km", mc, "India", "2019", "MKT-072", "75 km range in table")
v("energy_consumption", "Ather 450 Plus (2.7 kWh)", "25", "", "", "Wh/km", mc, "India", "2019", "MKT-072", "107 km")
v("energy_consumption", "Typical Indian e-2W", "20", "", "", "Wh/km", "modelled_estimate", "India", "2019", "MKT-072", "'about 2 kWh/100 km'")
v("energy_consumption_per_pkm", "e-2W (mostly low-speed) West Bengal", "28.67", "", "", "Wh/pkm", me, "West Bengal", "2022", "MKT-073", "Per passenger-km")
v("energy_consumption_per_pkm", "e-3W West Bengal", "43.25", "", "", "Wh/pkm", me, "West Bengal", "2022", "MKT-073", "Per passenger-km; mostly e-rickshaw")
v("real_world_penalty_bev", "Generic BEV (assumption)", "40", "", "", "% over type-approval", "assumed_in_source", "India", "2022", "MKT-072", "ICE/HEV 20%; plus India-average temperature penalty BEV 6%, ICE 4%")
# --- ICE comparators
v("fuel_economy_claimed", "Honda Activa 6G (110 cc)", "59.5", "", "", "km/l", mc, "India", "2026", "MKT-050", "ARAI")
v("fuel_economy_owner_reported", "Honda Activa 6G", "47", "", "", "km/l", sv, "India", "2026", "MKT-050", "ZigWheels user average")
v("fuel_economy_tested", "Honda Activa (2025)", "60", "54.4", "66.2", "km/l", me, "Mumbai", "2025", "MKT-049", "Combined 60; city 54.4; highway 66.2")
v("price_ex_showroom", "Honda Activa 6G", "76358", "", "", "INR", mc, "Delhi", "2026", "MKT-050", "STD variant")
v("fuel_economy_claimed", "Hero Splendor Plus (97 cc)", "70", "", "", "km/l", mc, "India", "2026", "MKT-052", "'with E20 fuel'; ZigWheels lists ARAI 69")
v("fuel_economy_owner_reported", "Hero Splendor Plus", "61", "", "", "km/l", sv, "India", "2026", "MKT-051", "ZigWheels user average")
v("price_ex_showroom", "Hero Splendor Plus", "78912", "", "", "INR", mc, "India", "2026", "MKT-051", "")
v("fuel_consumption_median", "Indian gasoline 2W (131 models)", "2", "", "", "L/100 km", mc, "India", "2019", "MKT-072", "Class-1 India average 1.7 L/100 km; ~15 kWh/100 km energy")
v("fuel_economy_claimed", "Piaggio Ape Xtra LDX diesel (ICE cargo 3W)", "22", "", "", "km/l", mc, "India", "2026", "MKT-069", "Payload 496 kg; INR 2.45 lakh")
v("fuel_economy_claimed", "Piaggio Ape Xtra LDX CNG", "22", "", "45", "km/kg", mc, "India", "2026", "MKT-069", "Page lists 22 km/kg and also '45+ km/kg' -- inconsistent")
v("fuel_economy_owner_reported", "Piaggio Ape Xtra LDX CNG", "38", "", "", "km/kg", sv, "Rajasthan", "2025", "MKT-070", "Single owner, ~50 km/day")
# --- e-3W
v("battery_capacity", "Bajaj RE E-TEC 9.0 (passenger L5M)", "8.9", "", "", "kWh", mc, "India", "2026", "MKT-061", "LFP")
v("range_certified", "Bajaj RE E-TEC 9.0", "178", "", "", "km", mc, "India", "2026", "MKT-061", "ARAI")
v("top_speed", "Bajaj RE E-TEC 9.0", "45", "", "", "km/h", mc, "India", "2026", "MKT-061", "4.5 kW continuous")
v("price_ex_showroom", "Bajaj RE E-TEC 9.0", "333294", "", "", "INR", mc, "Indore", "2026", "MKT-061", "Post EMPS subsidy")
v("battery_capacity", "Altigreen neEV (cargo L5N)", "11", "", "", "kWh", mc, "India", "2026", "MKT-062", "")
v("range_certified", "Altigreen neEV", "150", "", "", "km", mc, "India", "2026", "MKT-062", "Blog says 151 km (MKT-066)")
v("top_speed", "Altigreen neEV", "53", "", "", "km/h", mc, "India", "2026", "MKT-062", "")
v("payload", "Altigreen neEV", "550", "", "", "kg", mc, "India", "2023", "MKT-066", "")
v("battery_capacity", "Piaggio Ape E-Xtra FX Max (cargo)", "8.34", "", "", "kWh", mc, "India", "2026", "MKT-063", "Same page FAQ says 8 kWh")
v("range_on_road_claimed", "Piaggio Ape E-Xtra FX Max", "130", "125", "135", "km", mc, "India", "2026", "MKT-063", "Spec block '130+/-5 km'; FAQ on same page '115+/-5 km'")
v("range_on_road_claimed", "Piaggio Ape E-Xtra FX Max", "115", "110", "120", "km", mc, "India", "2026", "MKT-063", "FAQ figure on same page")
v("range_certified", "Piaggio Ape E-Xtra FX", "110", "", "", "km", mc, "India", "2024", "MKT-067", "HVT table from OEM site; 8 kWh; payload 480 kg")
v("range_claimed", "Piaggio Ape E-Xtra FX", "90", "", "", "km", mc, "India", "2023", "MKT-066", "Competitor blog; 8 kWh; 506 kg; 45 km/h")
v("battery_capacity", "Euler HiLoad EV", "13", "", "", "kWh", mc, "India", "2026", "MKT-064", "XR variant 13.44 kWh; 2023 blog says 12.4 kWh")
v("range_certified", "Euler HiLoad EV", "170", "", "", "km", mc, "India", "2026", "MKT-064", "HVT table lists 130 km (MKT-067); 2023 blog 150 km (MKT-066)")
v("range_certified", "Euler HiLoad EV", "130", "", "", "km", mc, "India", "2024", "MKT-067", "Conflicts with 170 km")
v("range_real_world_claimed", "Euler HiLoad EV", "", "110", "130", "km", mc, "India", "2026", "MKT-065", "'real-world range' as listed (not an independent test)")
v("payload", "Euler HiLoad EV DV", "688", "", "", "kg", mc, "India", "2026", "MKT-064", "HD 700 kg; PV 727 kg; XR 763 kg; GVW ~1.41 t")
v("price_ex_showroom", "Euler HiLoad EV", "", "394000", "432000", "INR", mc, "India", "2026", "MKT-064", "")
v("battery_capacity", "Mahindra Treo Zor", "7.37", "", "", "kWh", mc, "India", "2024", "MKT-068", "Official site unreachable; aggregator")
v("range_claimed", "Mahindra Treo Zor", "", "80", "125", "km", mc, "India", "2024", "MKT-068", "80 km 'typical driving range' (MKT-066) vs 125 km 'certified' in other listings; unresolved")
v("payload", "Mahindra Treo Zor", "550", "", "", "kg", mc, "India", "2024", "MKT-068", "GVW 995 kg; 50 km/h")
v("price_ex_showroom", "Mahindra Treo Zor", "", "288000", "298000", "INR", mc, "India", "2024", "MKT-068", "2026 blog lists 3.55-3.94 lakh (MKT-084)")
v("battery_capacity", "Mahindra Zor Grand", "10.24", "", "", "kWh", mc, "India", "2024", "MKT-067", "HVT from OEM site")
v("range_certified", "Mahindra Zor Grand", "153", "", "", "km", mc, "India", "2024", "MKT-067", "Payload 400 kg; GVW 998 kg")
v("battery_capacity", "Kinetic Green Safar Jumbo", "10.7", "", "", "kWh", mc, "India", "2024", "MKT-067", "Official page shows 'Coming soon' on 2026-12-15")
v("range_certified", "Kinetic Green Safar Jumbo", "140", "", "", "km", mc, "India", "2024", "MKT-067", "Payload 500 kg")
v("battery_capacity", "Bajaj Maxima XL Cargo E-TEC", "8.9", "", "", "kWh", mc, "India", "2024", "MKT-067", "")
v("range_certified", "Bajaj Maxima XL Cargo E-TEC", "149", "", "", "km", mc, "India", "2024", "MKT-067", "Payload 377 kg")
write("data/secondary/MKT_vehicle_specs.csv", DH, V)

# ---------------------------------------------------------------- literature matrix
LH = ["source_id", "authors", "title", "venue", "year", "doi", "url", "study_type", "geography", "vehicle_types", "methodology",
      "datasets_used", "quantitative_findings", "limitations", "research_gaps", "simulation_relevance", "verified"]
L = [
 ["MKT-071", "Kumaresan N; Rammohan A", S[70][2], "Heliyon", "2024", "10.1016/j.heliyon.2024.e40803", S[70][6], "field_trial", "India", "e-2W",
  "Lab rig (drive-cycle source, motor, battery) replays a 900 s real-world e-2W speed trace at ambient 15-40 degC; regression of energy on speed/temperature.",
  "One real-world urban cycle (11.85 km, mean 47.5 km/h); vehicle parameters of a 3.7 kWh, 112 kg scooter with 88 kg payload",
  "Energy 23.59-23.72 Wh/km; range 112.41 km at 15 degC, 114.53 km at 25 degC, 114.68 km at 40 degC vs 146 km certified (i.e. ~78% of certified); temperature effect only about +/-2%; cell temp +2.2 degC at extremes",
  "Single cycle, single vehicle spec, bench not road; no payload variation; no stop-heavy delivery cycle",
  "Payload and stop-frequency effects for delivery duty cycles not tested",
  "cost_emissions_per_delivery; battery_degradation", "yes"],
 ["MKT-072", "Abdul-Manan AFN; Gordillo Zavaleta V; Agarwal AK; Kalghatgi G; Amer AA", S[71][2], "Nature Communications", "2022", "10.1038/s41467-022-29620-x", S[71][6], "LCA", "India", "e-2W; ICE 2W; e-4W",
  "Life-cycle GHG model of >600 vehicles available in FY2018/19 with regional grid mixes; type-approval energy adjusted by real-world and temperature penalties.",
  "ARAI/OEM specs for 2W/4W models; CEA grid data",
  "Typical e-2W ~20 Wh/km (model list 13-30 Wh/km); median gasoline 2W 2 L/100 km (~15 kWh/100 km); e-2W ~20% GHG reduction today; assumed real-world penalty 40% BEV vs 20% ICE; temperature penalty 6% BEV, 4% ICE",
  "Passenger use; FY2018/19 model specs; penalties borrowed from US (Argonne) studies",
  "No India-measured real-world penalty for e-2W; delivery duty not considered",
  "cost_emissions_per_delivery; fleet_penetration", "yes"],
 ["MKT-073", "Majumdar D; Dutta A; Jash T", S[72][2], "Clean Technologies and Environmental Policy", "2022", "10.1007/s10098-022-02324-y", S[72][6], "empirical_survey", "West Bengal", "e-2W; e-3W",
  "On-road observation of e-2W and e-3W (mostly 25 km/h low-speed) in heterogeneous traffic; energy and plant-to-wheel emission accounting.",
  "Field measurements, West Bengal (abstract-level detail only)",
  "Specific energy 28.67 Wh/pkm (e-2W) and 43.25 Wh/pkm (e-3W); low-speed EVs may add to congestion",
  "Per passenger-km basis; low-speed passenger vehicles; full text not read",
  "Goods-delivery duty cycles and high-speed e-2W not covered",
  "congestion; cost_emissions_per_delivery", "yes"],
 ["MKT-077", "Hungund S", S[76][2], "medRxiv (preprint)", "2025", "10.1101/2025.11.11.25340043", S[76][6], "other", "India", "none",
  "Mixed-methods analysis of food-delivery eating patterns using public secondary data and surveys; reports hourly order shares.",
  "Swiggy 'How India Swiggy'd 2024', Zomato disclosures (secondary)",
  "Order shares: 9-11 AM 8.4%, 12-2 PM 32.7%, 7-10 PM 41.8%, 11 PM-2 AM 11.2%, 3-8 AM 5.9%; weekend +42%",
  "Not peer reviewed; hourly shares not traceable to a primary disclosure; misquotes Swiggy km (1.96 bn vs 96 bn printed)",
  "Shows absence of a primary hourly distribution for Indian delivery demand",
  "peak_demand", "yes (exists; content reliability low)"],
 ["MKT-078", "Zhang C; Xiao Z", S[77][2], "arXiv (preprint)", "2025", "10.48550/arxiv.2507.11584", S[77][6], "dataset_paper", "Beijing", "e-2W (riders, cycling routes)",
  "Reconstructs routes of instant-delivery waves from Ele.me records using map routing between action points.",
  "Ele.me desensitised records, Feb 2020",
  "79,648 delivery waves; 986 couriers; 267,529 orders; distance validation strong, duration moderate",
  "COVID month; China; routes are reconstructed not GPS",
  "No equivalent open dataset for Indian delivery riders",
  "peak_demand; mixed_fleet", "yes"],
 ["MKT-001", "NITI Aayog", S[0][2], "NITI Aayog", "2022", "", S[0][6], "policy_analysis", "India", "n/a",
  "Indirect estimation from PLFS-type workforce data using gig-like worker characteristics; projections by employment growth.",
  "PLFS/NSSO employment data",
  "6.8 M gig workers 2019-20; 7.7 M 2020-21 (projected); 23.5 M by 2029-30 (6.7% of non-agri workforce); ~half in retail trade and transportation",
  "Indirect method; no platform data; post-2020 figures are projections",
  "No city (Bengaluru) breakdown; no delivery-only count",
  "fleet_penetration", "yes"],
 ["MKT-018", "NCAER", S[17][2], "NCAER report", "2023", "", S[17][6], "empirical_survey", "India", "ICE 2W; e-2W",
  "Telephone survey of 924 food-delivery workers from one platform across 28 cities (Apr-May 2022).",
  "Primary survey",
  "Active workers 94.9 km/day (long shift 118, short 59); tier-1 long-shift 114 km/day; zone radius 12.1 km",
  "Single platform; self-reported distances; no hourly profile",
  "No measured GPS distances; no QC riders",
  "fleet_penetration; charging_queueing; TCO_breakeven", "yes"],
 ["MKT-016", "RMI", S[15][2], "RMI", "2022", "", S[15][6], "case_study", "Delhi", "e-2W; e-3W; ICE",
  "Roadmap based on Delhi delivery pilots with industry partners.",
  "Pilot data from delivery firms",
  "Delivery 2W ~70 km/day, 3W ~120 km/day; e-2W pilot avg 100 km/day; fuel INR 170/day petrol vs INR 9 electricity; e-2W range 80-120 km, e-3W 60-120 km",
  "Delhi; pilots; 2022 vehicle ranges",
  "Bengaluru-specific duty cycles absent",
  "TCO_breakeven; charging_queueing; fleet_penetration", "yes"],
 ["MKT-015", "ICCT", S[14][2], "ICCT research brief", "2026", "", S[14][6], "review", "Global", "e-2W; e-3W",
  "Compilation of national sales data for 2W/3W markets.",
  "National sales statistics",
  "Global e-2W 9.9 M in 2025 (8.4 M 2024); China 55.6% e-share, India ~6% (1.3 M of ~21 M)",
  "Sales not delivery-specific", "No delivery-segment split", "fleet_penetration", "yes"],
 ["MKT-017", "Prosus", S[16][2], "Prosus whitepaper", "2025", "", S[16][6], "policy_analysis", "India", "e-2W; e-3W",
  "Whitepaper on electrifying q-commerce and food delivery with case studies.",
  "Vahan; MoRTH; NITI",
  "2W e-sales penetration 5%, 3W cargo 53% (2024); on-road stock 1% and 22%; gig vehicles ~5-7% of vehicles on road",
  "Investor conflict of interest (Swiggy shareholder); own estimates",
  "States EV models not customised to delivery use",
  "fleet_penetration", "yes"],
]
write("literature/matrix_MKT.csv", LH, L)

# ---------------------------------------------------------------- PRISMA
PH = ["search_id", "date", "tool_or_database", "query", "filters", "records_returned", "screened_title_abstract", "full_text_assessed", "included", "exclusion_reasons"]
P = [
 ["MKT-S01", ACC, "Parallel Search web_search", "NITI Aayog gig platform economy 7.7 million 23.5 million | India gig workers estimate 2025 delivery | NITI Aayog India's Booming Gig and Platform Economy pdf", "none", 9, 9, 2, 2, "secondary aggregators duplicating NITI 5; non-English duplicate 1; parliamentary replies restating NITI 2 (noted, not registered)"],
 ["MKT-S02", ACC, "Parallel Search web_search", "Blinkit dark stores count shareholder letter 2025 | Swiggy Instamart dark stores orders Q2 FY26 | Zepto orders per day dark stores 2025 | quick commerce India market size 2025 Redseer", "none", 10, 10, 4, 6, "duplicate/aggregator 4"],
 ["MKT-S03", ACC, "Parallel Search web_search", "Swiggy DRHP delivery partners average distance per order | Zomato average delivery distance km per order | food delivery peak hours India lunch dinner share | delivery partner orders per day India study", "none", 9, 9, 3, 5, "anecdotal/opinion 2; duplicate 2"],
 ["MKT-S04", ACC, "Parallel Search web_search", "electric two-wheeler sales FY25 India Vahan | electric three-wheeler sales FY25 L5 Vahan | Karnataka EV registrations 2025 Bengaluru | JMK Research EV sales 2025", "none", 9, 9, 4, 7, "duplicate 2"],
 ["MKT-S05", ACC, "Parallel Search web_search", "Swiggy How India Swiggyd 2024 orders per minute peak | food delivery orders by hour India dinner peak share | Zomato average delivery distance km Bengaluru | quick commerce peak hours evening orders Bengaluru", "none", 10, 10, 3, 5, "no quantitative timing data 4; duplicate 1"],
 ["MKT-S06", ACC, "Parallel Search web_search", "Ather Rizta real world range test Autocar India | TVS iQube 3.4 kWh real world range test km | Ola S1 Pro real world range test claimed IDC | Bajaj Chetak real world range test Autocar", "none", 10, 10, 6, 7, "AMP duplicate 1; spec-only page 2"],
 ["MKT-S07", ACC, "Parallel Search web_search", "Euler HiLoad EV battery kWh range payload price | Mahindra Treo Zor battery range payload | Piaggio Ape E-Xtra FX Max battery range payload | Altigreen neEV HD | Bajaj RE E-TEC 9.0", "none", 9, 9, 5, 7, "duplicate 2"],
 ["MKT-S08", ACC, "Parallel Search web_search", "Yulu DeX GR specifications range top speed battery | Hero Electric NYX HX specifications | Okinawa Dual 100 specifications | Yulu Miracle battery range top speed", "none", 10, 10, 4, 6, "manufacturer marketing without numbers 2; duplicate 2"],
 ["MKT-S09", ACC, "OpenAlex API (works search)", "electric two-wheeler delivery India; electric three-wheeler energy consumption India; last mile delivery electric vehicles India; food delivery gig workers Bengaluru; electric scooter real-world energy consumption; quick commerce dark store India", "from_publication_date 2018-01-01; 15 per query", 90, 90, 1, 4, "off-topic/non-India 52; low-quality or predatory venue 26; adoption-only/consumer 6; duplicate 2 (raw JSON in data/raw/MKT/openalex_2026-12-15)"],
 ["MKT-S10", ACC, "Parallel Search web_search", "ICCT electric two-wheelers delivery fleets India km per day | WRI India electric two-wheeler gig delivery Bengaluru | RMI NITI Aayog Shoonya last mile delivery EV share | IEA Global EV Outlook 2025 India electric three-wheelers", "none", 10, 10, 6, 6, "rural/other scope 2; campaign PR without data 2"],
 ["MKT-S11", ACC, "Firecrawl firecrawl_research_search_papers", "real-world energy consumption Wh/km electric two-wheeler or three-wheeler India driving cycle payload temperature", "from 2018-01-01; k=15", 15, 15, 2, 4, "4W-only 4; non-India micromobility 3; battery/grid not consumption 4"],
 ["MKT-S12", ACC, "OpenAlex API (works search)", "food delivery trip distance India platform; electric two-wheeler payload energy consumption; e-rickshaw energy consumption kWh per km; gig delivery riders electric vehicle India survey; instant delivery riders order distance; two-wheeler fuel economy real-world India", "from_publication_date 2016-01-01; 12 per query", 72, 72, 0, 1, "off-topic 48; non-India 15; low-quality venue 7; duplicate 1"],
 ["MKT-S13", ACC, "Parallel Search web_search", "Honda Activa 6G real world mileage tested | Hero Splendor Plus ARAI mileage real world | Bajaj RE CNG mileage km/kg | Piaggio Ape Xtra diesel mileage", "none", 9, 9, 6, 6, "passenger-variant or duplicate 3; Bajaj RE ICE not found"],
 ["MKT-S14", ACC, "Parallel Search web_search", "India e-commerce shipments per day 2025 | Bain How India Shops Online 2025 | Redseer food delivery market size | quick commerce GMV India FY25 Redseer", "none", 9, 9, 5, 6, "secondary blogs 3 (one used only to locate Redseer discrepancy)"],
 ["MKT-S15", ACC, "Parallel Search web_search", "Karnataka gig workers number estimate Bengaluru | Bengaluru dark stores count CLSA 2026 | Zepto DRHP orders per dark store | Bengaluru quick commerce share of orders", "none", 9, 9, 4, 4, "blogs without primary sourcing 3; duplicate 2"],
 ["MKT-S16", ACC, "Parallel Search web_search", "TVS iQube IDC range price official | Ather Rizta IDC range official | Ola S1 X / S1 Pro Gen 3 | Mahindra Treo Zor official | Piaggio Ape E-Xtra FX Max official", "none", 9, 9, 7, 7, "duplicate variant pages 2"],
 ["MKT-S17", ACC, "Parallel Search web_search", "Zomato shareholder letter average delivery distance km | delivery riders km per day India survey | quick commerce orders evening peak share | Fairwork India km per day", "none", 9, 9, 4, 5, "anecdotal 1; brokerage model assumptions 1; non-delivery 2"],
]
write("literature/prisma_MKT.csv", PH, P)
