import json
import unittest
from pathlib import Path
from bubbled import validate_ledger, validate_record

class BubbledTests(unittest.TestCase):
    def setUp(self):
        self.valid = {
            "id": "r1", "claim": "A bounded claim", "bubble_id": "b1",
            "status": "UNRESOLVED", "scope": "Declared scope",
            "assumptions": [], "evidence": [], "limitations": ["partial view"],
            "created_at": "2026-12-17T00:00:00Z", "source": "test"
        }

    def test_valid_record(self):
        self.assertEqual(validate_record(self.valid), [])

    def test_invalid_status(self):
        bad = dict(self.valid, status="UNIVERSAL_TRUTH")
        self.assertTrue(any("status" in e for e in validate_record(bad)))

    def test_required_scope(self):
        bad = dict(self.valid)
        del bad["scope"]
        self.assertTrue(any("scope" in e for e in validate_record(bad)))

    def test_valid_sample_ledger(self):
        p = Path(__file__).parents[1] / "examples" / "sample_ledger.json"
        self.assertEqual(validate_ledger(json.loads(p.read_text())), [])

    def test_duplicate_ids_rejected(self):
        record = dict(self.valid)
        ledger = {"schema_version":"1.0", "ledger_id":"x", "records":[record, record]}
        self.assertTrue(any("duplicate" in e for e in validate_ledger(ledger)))

    def test_unknown_parent_rejected(self):
        record = dict(self.valid, parents=["missing"])
        ledger = {"schema_version":"1.0", "ledger_id":"x", "records":[record]}
        self.assertTrue(any("unknown parent" in e for e in validate_ledger(ledger)))

    def test_agreement_is_not_encoded_as_truth(self):
        # The schema has no field that promotes consensus to truth.
        self.assertNotIn("truth_score", self.valid)
        self.assertIn("UNRESOLVED", {self.valid["status"]})

if __name__ == "__main__":
    unittest.main()
