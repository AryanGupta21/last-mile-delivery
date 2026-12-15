# Public data suitability · 15 December 2026

[Catalogue with access steps, licences and calibration](DAT_catalogue.csv) · [source keys](../registry/sources_DAT.csv) · [shortlist decisions](../literature/prisma_DAT.csv)

Sixteen candidates retained for specific uses. DAT-012 remains a reserve because the unauthenticated request failed. Screening counts refer to selected dataset records, not search engine hit counts or full papers. Search excerpts establish discoverability only. Unconfirmed licence means obtain permission or confirm applicable terms before redistribution. Do not publish the raw folder. Meituan specifically restricts redistribution and requests acknowledgement. Keep OSM attribution and share-alike obligations with derived databases. Check [OSM terms](https://www.openstreetmap.org/copyright) and [weather API terms](https://open-meteo.com/) at acquisition.

## Recommended sequence

1. Reproduce reference objectives on Solomon, then Schneider, then vary energy limits in WCCI (DAT-005–007). Compare distance only after verifying precision, fleet priority and recharge conventions. None yields an Indian range estimate.
2. Use DAT-009–011 as geographic layers. Use the dated boundary as an analytical partition only. The node and way set is fully contained in CHG. The extra object is relation 20357586. Only 14 of 55 node/way records expose capacity. Neither set establishes unique operating sites. Test site access in person before estimating congestion. OCM is optional.
3. For grocery and meals use MDRP for controlled schedules and Meituan to inspect dispatch batches (DAT-004, DAT-003). For e-commerce use Amazon for constraints and LaDe for task sequences (DAT-001, DAT-002). Dispatch time is downstream of demand. The elapsed time from acceptance to completion includes travel and possibly other orders. Neither interval directly measures door service. Validate using separate placement, ready, arrival and handover times. Split validation by day and courier to reduce leakage.
4. Check vehicle energy methods using VED (DAT-008), with local metering essential for coefficients. Overlay congestion and weather (DAT-014–015) on the same dates and spatial extent when available. A typical weekday profile cannot estimate rain effects on individual routes. DAT-013 describes registrations only. DAT-016–017 describe price exposure, with receipts needed to measure actual rider expenses.

## Reproduction

Run `python3 -I scripts/collection/DAT_inspect_samples.py data/raw/DAT` from the project root for local field checks. The sample paths are relative to data/raw/DAT unless another track is identified. For large sources follow the catalogue URL and access fields, select the documented partition, save dated downloads and hashes separately, and verify usage terms before merging. Sample counts refer to the local files, unless marked overall or listing. Cross-track overlaps with DEM-002, TCO-027, CHG and BLR are catalogue pointers, not independent observations. No new samples were needed to inspect the existing schemas.
