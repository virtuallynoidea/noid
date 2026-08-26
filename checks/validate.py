#!/usr/bin/env python3
"""Validate the NOID 0.1 public fixtures without third-party dependencies."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = REPOSITORY_ROOT / "schemas" / "noid-work.schema.json"
TEAMS_PATH = REPOSITORY_ROOT / "teams"


def load_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def resolve_reference(root_schema: dict[str, Any], reference: str) -> dict[str, Any]:
    if not reference.startswith("#/"):
        raise ValueError(f"Only local schema references are supported: {reference}")

    value: Any = root_schema
    for part in reference[2:].split("/"):
        key = part.replace("~1", "/").replace("~0", "~")
        value = value[key]

    if not isinstance(value, dict):
        raise ValueError(f"Schema reference does not resolve to an object: {reference}")
    return value


def type_matches(value: Any, expected: str) -> bool:
    checks = {
        "object": lambda item: isinstance(item, dict),
        "array": lambda item: isinstance(item, list),
        "string": lambda item: isinstance(item, str),
        "number": lambda item: isinstance(item, (int, float)) and not isinstance(item, bool),
        "integer": lambda item: isinstance(item, int) and not isinstance(item, bool),
        "boolean": lambda item: isinstance(item, bool),
        "null": lambda item: item is None,
    }
    return checks[expected](value)


def validate_value(
    value: Any,
    rule: dict[str, Any],
    root_schema: dict[str, Any],
    location: str = "$",
) -> list[str]:
    errors: list[str] = []

    if "$ref" in rule:
        resolved = resolve_reference(root_schema, rule["$ref"])
        return validate_value(value, resolved, root_schema, location)

    if "const" in rule and value != rule["const"]:
        errors.append(f"{location}: expected constant {rule['const']!r}")

    if "enum" in rule and value not in rule["enum"]:
        errors.append(f"{location}: expected one of {rule['enum']!r}")

    expected_type = rule.get("type")
    if expected_type and not type_matches(value, expected_type):
        errors.append(f"{location}: expected {expected_type}, found {type(value).__name__}")
        return errors

    if isinstance(value, str):
        if len(value) < rule.get("minLength", 0):
            errors.append(f"{location}: string is shorter than allowed")
        pattern = rule.get("pattern")
        if pattern and re.search(pattern, value) is None:
            errors.append(f"{location}: value does not match {pattern!r}")

    if isinstance(value, dict):
        required = rule.get("required", [])
        for key in required:
            if key not in value:
                errors.append(f"{location}: missing required property {key!r}")

        properties = rule.get("properties", {})
        if rule.get("additionalProperties") is False:
            for key in value:
                if key not in properties:
                    errors.append(f"{location}: unexpected property {key!r}")

        for key, child_rule in properties.items():
            if key in value:
                errors.extend(
                    validate_value(value[key], child_rule, root_schema, f"{location}.{key}")
                )

    if isinstance(value, list):
        if len(value) < rule.get("minItems", 0):
            errors.append(f"{location}: array has fewer items than allowed")

        if rule.get("uniqueItems"):
            normalised = [json.dumps(item, sort_keys=True) for item in value]
            if len(normalised) != len(set(normalised)):
                errors.append(f"{location}: array items must be unique")

        item_rule = rule.get("items")
        if isinstance(item_rule, dict):
            for index, item in enumerate(value):
                errors.extend(
                    validate_value(item, item_rule, root_schema, f"{location}[{index}]")
                )

        contains_rule = rule.get("contains")
        if isinstance(contains_rule, dict):
            matches = [
                not validate_value(item, contains_rule, root_schema, f"{location}[{index}]")
                for index, item in enumerate(value)
            ]
            if not any(matches):
                errors.append(f"{location}: no array item satisfies the required contains rule")

    return errors


def validate_document(document: Any, schema: dict[str, Any]) -> list[str]:
    errors = validate_value(document, schema, schema)

    if isinstance(document, dict) and isinstance(document.get("participants"), list):
        participant_ids = [
            participant.get("id")
            for participant in document["participants"]
            if isinstance(participant, dict)
        ]
        if len(participant_ids) != len(set(participant_ids)):
            errors.append("$.participants: participant identifiers must be unique")

    return errors


def validate_repository() -> int:
    schema = load_json(SCHEMA_PATH)
    example_paths = sorted(TEAMS_PATH.rglob("*.noid.json"))
    failures = 0

    if not example_paths:
        print("FAIL no public work definitions found")
        return 1

    for path in example_paths:
        try:
            document = load_json(path)
        except (OSError, json.JSONDecodeError) as error:
            print(f"FAIL {path.relative_to(REPOSITORY_ROOT)}: {error}")
            failures += 1
            continue

        errors = validate_document(document, schema)
        if errors:
            print(f"FAIL {path.relative_to(REPOSITORY_ROOT)}")
            for error in errors:
                print(f"  - {error}")
            failures += 1
        else:
            print(f"PASS {path.relative_to(REPOSITORY_ROOT)}")

    if failures:
        print(f"\n{failures} example file(s) failed validation")
        return 1

    print(f"\nAll {len(example_paths)} public work definitions passed structural validation")
    return 0


if __name__ == "__main__":
    sys.exit(validate_repository())
