"""Read-only structural checks for a clone without raw data."""
import csv
from collections import Counter
from pathlib import Path

root = Path(__file__).resolve().parents[1]


def rows(name, key):
    with (root / name).open(encoding="utf-8-sig", newline="") as f:
        records = list(csv.DictReader(f, strict=True))
    ids = set()
    for line, row in enumerate(records, 1):
        if None in row or None in row.values() or not row.get(key) or row[key] in ids:
            raise ValueError(f"{name} record {line} has invalid columns or {key}")
        ids.add(row[key])
    if not ids:
        raise ValueError(f"Empty table {name}")
    print(name, len(records))
    return records


sources = {r["source_id"] for r in rows("registry/source_registry.csv", "source_id")}
for name, key, ref in [
    ("literature/review_matrix.csv", "source_id", "source_id"),
    ("docs/parameter_gaps.csv", "gap_id", "evidence_anchor"),
    ("docs/simulation_parameter_inventory.csv", "record_id", "source_id"),
]:
    table = rows(name, key)
    missing = {r[ref] for r in table} - sources
    if missing:
        raise ValueError(f"{name} unknown sources {missing}")
print(Counter(r["claim_check"] for r in table))
