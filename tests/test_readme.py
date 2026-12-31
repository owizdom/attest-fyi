"""The README must say what the audit it cites found.
Run: python3 -m unittest tests.test_readme
"""
import json
import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class Readme(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open(os.path.join(ROOT, "README.md")) as f:
            cls.readme = " ".join(f.read().split())
        with open(os.path.join(ROOT, "results", "cycle-44.json")) as f:
            cls.audit = json.load(f)

    def test_trust_gap_is_the_audited_one(self):
        s = self.audit["summary"]
        self.assertIn("14 September 2026, it was %d%%" % s["trust_gap_pct"], self.readme)
        self.assertNotIn("41%", self.readme)

    def test_counts_match_the_audit(self):
        s = self.audit["summary"]
        self.assertIn("Only %d providers of the %d could be compared" % (s["with_reference"], s["providers"]), self.readme)
        self.assertIn("other %d of %d could not be confirmed" % (s["model_unverified"], s["providers"]), self.readme)
        self.assertIn("%d providers had a seal that verified" % s["seals_verified"], self.readme)

    def test_no_seal_is_said_to_name_the_model(self):
        bound = [p["id"] for p in self.audit["providers"] if (p.get("attestation") or {}).get("binds_model")]
        self.assertEqual(bound, [])
        self.assertIn("no seal said which model was running", self.readme)

    def test_every_audited_provider_is_named(self):
        for p in self.audit["providers"]:
            self.assertIn(p["displayName"].split(" (")[0].replace(".ai", ""), self.readme)

    def test_numbers_are_not_called_illustrative(self):
        self.assertNotIn("illustrative", self.readme)

    def test_fingerprint_claims_what_the_code_does(self):
        self.assertNotIn("log-probabilities", self.readme)
        self.assertNotIn("every raw transcript is published", self.readme)


if __name__ == "__main__":
    unittest.main()
