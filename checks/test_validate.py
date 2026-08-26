#!/usr/bin/env python3

import copy
import importlib.util
import unittest
from pathlib import Path


CHECKS_PATH = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("noid_validate", CHECKS_PATH / "validate.py")
assert SPEC and SPEC.loader
VALIDATE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(VALIDATE)

REPOSITORY_SPEC = importlib.util.spec_from_file_location(
    "noid_check_repository", CHECKS_PATH / "check_repository.py"
)
assert REPOSITORY_SPEC and REPOSITORY_SPEC.loader
CHECK_REPOSITORY = importlib.util.module_from_spec(REPOSITORY_SPEC)
REPOSITORY_SPEC.loader.exec_module(CHECK_REPOSITORY)

TEAM_ROOT = VALIDATE.TEAMS_PATH / "harbour-bicycle-refund"
DEMO_SPEC = importlib.util.spec_from_file_location("noid_demo", TEAM_ROOT / "run_demo.py")
assert DEMO_SPEC and DEMO_SPEC.loader
DEMO = importlib.util.module_from_spec(DEMO_SPEC)
DEMO_SPEC.loader.exec_module(DEMO)


class PublicValidationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = VALIDATE.load_json(VALIDATE.SCHEMA_PATH)
        cls.example = VALIDATE.load_json(
            VALIDATE.TEAMS_PATH / "harbour-bicycle-refund" / "work.noid.json"
        )

    def test_public_example_is_valid(self):
        self.assertEqual([], VALIDATE.validate_document(self.example, self.schema))

    def test_missing_prohibition_is_rejected(self):
        document = copy.deepcopy(self.example)
        document["boundaries"]["prohibited"] = []
        errors = VALIDATE.validate_document(document, self.schema)
        self.assertTrue(any("fewer items" in error for error in errors))

    def test_definition_requires_a_human_participant(self):
        document = copy.deepcopy(self.example)
        document["participants"] = [
            participant
            for participant in document["participants"]
            if participant["type"] != "human"
        ]
        errors = VALIDATE.validate_document(document, self.schema)
        self.assertTrue(any("contains rule" in error for error in errors))

    def test_structural_validation_is_not_runtime_approval(self):
        document = copy.deepcopy(self.example)
        document["lifecycle"]["state"] = "certified"
        errors = VALIDATE.validate_document(document, self.schema)
        self.assertTrue(any("expected one of" in error for error in errors))

    def test_demo_matches_expected_evidence_receipt(self):
        expected = VALIDATE.load_json(TEAM_ROOT / "expected-output.json")
        self.assertEqual(expected, DEMO.run())

    def test_repository_check_rejects_generated_python_artifacts(self):
        self.assertTrue(
            CHECK_REPOSITORY.is_generated_artifact(
                Path("checks/__pycache__/validate.cpython-314.pyc")
            )
        )
        self.assertTrue(
            CHECK_REPOSITORY.is_generated_artifact(Path("checks/validate.pyc"))
        )
        self.assertFalse(
            CHECK_REPOSITORY.is_generated_artifact(Path("checks/validate.py"))
        )


if __name__ == "__main__":
    unittest.main()
