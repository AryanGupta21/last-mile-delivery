#!/bin/sh
# Download key public TCO reports (PDF) into data/raw/TCO/<subfolder>/ for traceability. Do not execute downloaded files.
BASE="$(cd "$(dirname "$0")/../.." && pwd)/data/raw/TCO"
dl() { mkdir -p "$BASE/$1"; curl -sL -A "research-client/1.0" --max-time 120 -o "$BASE/$1/$2" "$3"; ls -l "$BASE/$1/$2" | awk '{print $5, $9}'; }
dl icct_2021_swap_vs_charging cost-compare-india-ice-2ws-nov21.pdf "https://theicct.org/wp-content/uploads/2021/12/cost-compare-india-ice-2ws-ldvs-nov21.pdf"
dl ceew_2025_tco cost-of-ownership-ceew-2025.pdf "https://www.ceew.in/sites/default/files/cost-of-ownership-for-different-vehicle-segments-fuels-and-powertrains.pdf"
dl nrdc_asci_2025_hyderabad hyderabad-fleet-electrification-2025.pdf "https://www.nrdcindia.org/pdf/HYDERABAD-S-JOURNEY-TO-ZERO-EMISSIONS-A-Roadmap-for-Fleet-Electrification.pdf"
dl kerc_2025_tariff_annex9 TariffOrder-2025Annexure-9.pdf "https://bescom.karnataka.gov.in/storage/pdf-files/Customer%20Relations/TariffOrder-2025Annexure-9.pdf"
dl loksabha_2026_pmedrive AU1406.pdf "https://sansad.in/getFile/lsapps/loksabhaquestions/annex/188/AU1406_8fugQw.pdf?source=lsapps"
