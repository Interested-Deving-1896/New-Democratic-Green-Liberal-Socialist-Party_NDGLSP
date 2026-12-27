from __future__ import annotations

import copy
import json
import unittest
from pathlib import Path

import yaml

from validate_project_profile import validate

ROOT = Path(__file__).resolve().parents[1]


class ProjectProfileTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = json.loads((ROOT / "schemas/ndglsp-project-profile.schema.json").read_text())
        cls.profile = yaml.safe_load((ROOT / "config/fsa-project-profile.yml").read_text())

    def test_profile_is_valid(self):
        self.assertEqual(validate(self.profile, self.schema), [])

    def test_campaign_finance_firewall_is_mandatory(self):
        profile = copy.deepcopy(self.profile)
        profile["safeguards"]["no_campaign_finance"] = False
        self.assertTrue(validate(profile, self.schema))

    def test_workstreams_require_human_review(self):
        profile = copy.deepcopy(self.profile)
        profile["workstreams"][0]["human_review_required"] = False
        self.assertTrue(validate(profile, self.schema))

    def test_duplicate_workstream_ids_are_rejected(self):
        profile = copy.deepcopy(self.profile)
        profile["workstreams"].append(copy.deepcopy(profile["workstreams"][0]))
        self.assertTrue(any("unique ids" in error for error in validate(profile, self.schema)))


    def test_malformed_workstreams_return_validation_errors(self):
        for malformed in (None, 7, "not-a-list"):
            profile = copy.deepcopy(self.profile)
            profile["workstreams"] = malformed
            with self.subTest(workstreams=malformed):
                self.assertTrue(validate(profile, self.schema))


if __name__ == "__main__":
    unittest.main()
