#!/usr/bin/env bash
# Track POL: download primary policy documents (raw, untrusted) into data/raw/POL/<id>/
# Usage: bash scripts/collection/download_POL.sh   (run from project root)
# Each download goes in its own subfolder. Files are never executed.
set -u
BASE="$(cd "$(dirname "$0")/../.." && pwd)/data/raw/POL"
mkdir -p "$BASE"
UA="Mozilla/5.0 (research-downloader)"

dl () {  # dl <subfolder> <filename> <url>
  mkdir -p "$BASE/$1"
  if curl -sSL --max-time 120 -A "$UA" -o "$BASE/$1/$2" "$3"; then
    echo "OK   $1/$2  $(wc -c < "$BASE/$1/$2") bytes  $(file -b "$BASE/$1/$2" | cut -c1-40)"
  else
    echo "FAIL $1/$2  $3"
  fi
}

# National
dl POL-001_pmedrive_gazette_2026-08-10 SO4424E_2026-08-10.pdf "https://egazette.gov.in/WriteReadData/2026/275344.pdf"
dl POL-002_mhi_ls_1406_2026-07-28 lsauq_1406.pdf "https://heavyindustries.gov.in/sites/default/files/2026-07/lsauq_1406.pdf"
dl POL-003_mhi_rs_2330_2026-08-07 rsauq_2330.pdf "https://www.heavyindustries.gov.in/sites/default/files/2026-08/rsauq_2330.pdf"
dl POL-005_emps_gazette_2024-03-13 emps-2024.pdf "https://heavyindustries.gov.in/sites/default/files/2024-03/emps-2024.pdf"
dl POL-007_rs_committee_324_2023-12 RS_DRSC_324.pdf "https://sansad.in/getFile/rsnew/Committee_site/Committee_File/ReportFile/17/190/324_2023_12_14.pdf?source=rajyasabha"
dl POL-008_cag_report10_2026 CAG_Report_10_2026.pdf "https://cag.gov.in/uploads/download_audit_report/2026/CAG-Report-no.-10-of-2026-English-06a7d48d05c4f65.94316820.pdf"
dl POL-013_mhi_ls_458_2026-07-21 AU458.pdf "https://sansad.in/getFile/lsapps/loksabhaquestions/annex/188/AU458_MNKbgO.pdf?source=lsapps"
dl POL-014_mhi_rs_1526_2026-07-31 AU1526.pdf "https://sansad.in/getFile/annex/271/AU1526_aGTPZl.pdf?source=pqars"
dl POL-017_morth_ls_2815_2024-12-12 AU2815.pdf "https://sansad.in/getFile/loksabhaquestions/annex/183/AU2815_GS15zn.pdf?source=pqals"
dl POL-019_morth_aggregator_guidelines_2025 MVAG_2025.pdf "https://morth.nic.in/sites/default/files/circulars_document/MV-Aggregators-Guidelines-2025%20-%20English%20and%20Hindi.pdf"
# Karnataka
dl POL-021_karnataka_kcmp_2025 KCMP_GO_2025-02-11.pdf "https://erajyapatra.karnataka.gov.in/WriteReadData/2025/8211.pdf"
dl POL-024_karnataka_gig_act_2025 Act72of2025KA.pdf "https://prsindia.org/files/bills_acts/acts_states/karnataka/2025/Act72of2025KA.pdf"
dl POL-026_kerc_tariff_2025 KERC_Annexure9.pdf "https://bescom.karnataka.gov.in/storage/pdf-files/Customer%20Relations/TariffOrder-2025Annexure-9.pdf"
# Delhi
dl POL-030_delhi_aggregator_scheme_2023 DL_gazette_250308.pdf "https://egazette.gov.in/WriteReadData/2023/250308.pdf"
dl POL-032_delhi_ev_policy_2026 delhi_ev_policy_2026-30.pdf "https://transport.delhi.gov.in/sites/default/files/Transport/circulars-orders/delhi_ev_policy_2026-30_0.pdf"
dl POL-033_delhi_ev_policy_2020 Delhi_EV_Policy_2020.pdf "https://transport.delhi.gov.in/sites/default/files/transport_data/Delhi%20Electric%20Vehicles%20Policy,%202020.pdf"
# Maharashtra
dl POL-036_maharashtra_ev_policy_2025 MH_EV_Policy_2025.pdf "https://transport.maharashtra.gov.in/Site/Upload/GR/EV%20Policy%202025%20dated%2023-05-2025.pdf"
# Voluntary
dl POL-040_shoonya_at_4 Shoonya-at-4-Brief.pdf "https://shoonya.info/wp-content/uploads/2025/10/Shoonya-at-4-Brief.pdf"
# Think-tank analyses
dl POL-043_icct_fame2_2024 ICCT_FAME_II.pdf "https://theicct.org/wp-content/uploads/2024/06/ID-169-FAME-opps_report_final.pdf"
