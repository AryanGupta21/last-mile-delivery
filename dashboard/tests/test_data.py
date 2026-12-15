"""Data-layer tests (standard library unittest). Run: python3 -I -m unittest discover -s dashboard/tests -t dashboard"""
import csv, json, os, re, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
DASH = os.path.dirname(HERE)
ROOT = os.path.dirname(DASH)
DATA = os.path.join(DASH, "public", "data")
SUP = os.path.join(DASH, "data_supplement")
SEC = os.path.join(ROOT, "data", "secondary")
DS = ["cost", "charging", "adoption", "context", "sim_params"]


def load(n):
    with open(os.path.join(DATA, n + ".json"), encoding="utf-8") as f:
        return json.load(f)


def rcsv(p):
    with open(p, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


class T(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = {k: load(k) for k in DS}
        cls.src = {s["source_id"]: s for s in load("sources")["sources"]}
        cls.man = load("manifest")

    def recs(self):
        for k in DS:
            for r in self.d[k]["records"]:
                yield k, r

    def test_source_ids_resolve(self):
        for k, r in self.recs():
            self.assertIn(r["source_id"], self.src, r["id"])
            self.assertTrue(self.src[r["source_id"]]["url"], r["source_id"])

    def test_no_held_rows(self):
        for k, r in self.recs():
            self.assertNotEqual(r["verification"], "held", r["id"])
            self.assertFalse(r["claim_check"].lower().startswith("hold"), r["id"])
        held = {x["id"] for x in self.man["excluded"] if x["reason"].startswith("hold")}
        inv = rcsv(os.path.join(ROOT, "docs", "simulation_parameter_inventory.csv"))
        expected = {x["record_id"] for x in inv if x["claim_check"].startswith("hold")}
        ids = {r["id"] for k, r in self.recs()}
        self.assertFalse(ids & expected)
        self.assertTrue(held <= expected)

    def test_unit_and_year_present(self):
        for k, r in self.recs():
            self.assertTrue(r["unit"].strip(), r["id"])
            self.assertTrue(str(r["year"]).strip(), r["id"])

    def test_verification_values(self):
        ok = {"checked", "unverified", "supplement-read"}
        for k, r in self.recs():
            self.assertIn(r["verification"], ok, r["id"])
            if r["origin"] == "supplement":
                self.assertEqual(r["verification"], "supplement-read")

    def test_counts_match_csv(self):
        for ds, tables in self.man["tables"].items():
            for stem, c in tables.items():
                n = len(rcsv(os.path.join(SEC, stem + ".csv")))
                self.assertEqual(n, c["rows_in_csv"], stem)
            repo_out = sum(1 for r in self.d[ds]["records"] if r["origin"] == "repo")
            self.assertEqual(repo_out, sum(c["included"] for c in tables.values()), ds)
        for fname, n in self.man["supplement"].items():
            self.assertEqual(len(rcsv(os.path.join(SUP, fname))), n, fname)
        self.assertEqual(len(self.d["charging"]["osm_stations"]["objects"]), 56)
        self.assertEqual(self.man["osm"], {"csv_rows": 56, "json_objects": 56})

    def test_unique_ids_per_dataset(self):
        for k in DS:
            ids = [r["id"] for r in self.d[k]["records"]]
            self.assertEqual(len(ids), len(set(ids)), k)

    def test_supplement_has_retrieval_log_entry(self):
        with open(os.path.join(DASH, "data_supplement", "retrieval_log.md"), encoding="utf-8") as f:
            log = f.read()
        sources = {s["source_id"] for s in rcsv(os.path.join(SUP, "source_registry_supplement.csv"))}
        for fname in ("supplement_cost.csv", "supplement_charging.csv", "supplement_adoption.csv"):
            for row in rcsv(os.path.join(SUP, fname)):
                self.assertTrue(row["retrieval_id"], row["parameter"])
                self.assertRegex(log, r"\b" + re.escape(row["retrieval_id"]) + r"\b")
                self.assertIn(row["source_id"], sources)
                self.assertEqual(row["verification"], "supplement-read")
                self.assertTrue(row["notes"].strip(), "locator missing: " + row["parameter"])
        for sid in sources:
            self.assertIn(sid, log)

    def test_supplement_never_labels_overseas_as_bengaluru(self):
        for fname in ("supplement_cost.csv", "supplement_charging.csv", "supplement_adoption.csv"):
            for row in rcsv(os.path.join(SUP, fname)):
                if row["geography"] == "Bengaluru":
                    self.assertNotRegex(row["notes"], r"NOT Bengaluru|Surat|Gurugram", row["parameter"])
                self.assertNotIn("Surat", row["geography"] if row["geography"] == "Bengaluru" else "")

    def test_swiggy_mileage_excluded(self):
        for k, r in self.recs():
            self.assertNotEqual(r["parameter"], "annual_partner_km")

    def test_derived_midpoints_flagged(self):
        flagged = [r for k, r in self.recs() if "derived" in r["flags"]]
        self.assertTrue(flagged)
        for r in flagged:
            self.assertRegex(r["notes"], re.compile(r"midpoint|mid-point|calculated|our division|derived|computed|converted", re.I))

    def test_sim_params_lists_missing(self):
        self.assertGreaterEqual(len(self.d["sim_params"]["missing"]), 5)


if __name__ == "__main__":
    unittest.main()
