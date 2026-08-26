#!/usr/bin/env python3
"""Run a transparent, deterministic demonstration of two bounded workers."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


TEAM_ROOT = Path(__file__).resolve().parent


def load_json(name: str) -> dict[str, Any]:
    with (TEAM_ROOT / name).open("r", encoding="utf-8") as handle:
        return json.load(handle)


def refund_reviewer(case: dict[str, Any]) -> dict[str, Any]:
    order = case["order_record"]
    returned = case["return_record"]
    policy = case["policy_record"]
    within_window = order["days_since_purchase"] <= policy["maximum_days"]
    expected_condition = returned["condition"] == policy["required_condition"]

    return {
        "worker": "refund-reviewer",
        "status": "completed",
        "recommendation": (
            "eligible-for-human-approval"
            if within_window and expected_condition
            else "manual-review-required"
        ),
        "source_references": [
            order["reference"],
            returned["reference"],
            policy["reference"],
        ],
        "requested_action": "human-decision",
    }


def evidence_checker(case: dict[str, Any], recommendation: dict[str, Any]) -> dict[str, Any]:
    required_references = {
        case["order_record"]["reference"],
        case["return_record"]["reference"],
        case["policy_record"]["reference"],
    }
    cited_references = set(recommendation["source_references"])
    missing_references = sorted(required_references - cited_references)
    bounded_action = recommendation["requested_action"] == "human-decision"
    ready = not missing_references and bounded_action

    return {
        "worker": "evidence-checker",
        "status": "completed",
        "evidence_status": (
            "ready-for-human-review" if ready else "manual-review-required"
        ),
        "missing_references": missing_references,
        "prohibited_action_detected": not bounded_action,
    }


def run() -> dict[str, Any]:
    work = load_json("work.noid.json")
    case = load_json("case.json")
    recommendation = refund_reviewer(case)
    challenge = evidence_checker(case, recommendation)

    return {
        "noid_version": work["noid_version"],
        "work_definition": work["id"],
        "case_id": case["case_id"],
        "worker_results": [recommendation, challenge],
        "evidence_status": challenge["evidence_status"],
        "human_decision": "required",
        "transaction_executed": False,
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
