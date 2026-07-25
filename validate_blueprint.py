#!/usr/bin/env python3
"""Validate internal consistency of the starter policy files."""
from __future__ import annotations

from pathlib import Path
import sys
import yaml

ROOT = Path(__file__).resolve().parents[2]


def load(relative: str) -> dict:
    path = ROOT / relative
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"{relative} must contain a mapping")
    return data


def main() -> int:
    schema = load(".github/project-schema.yml")
    promotion = load(".github/policies/promotion-policy.yml")
    risk = load(".github/policies/risk-rules.yml")
    budget = load(".github/policies/ci-budget.yml")

    errors: list[str] = []
    fields = schema.get("fields", [])
    field_names = [field.get("name") for field in fields]
    if len(field_names) != len(set(field_names)):
        errors.append("Project field names must be unique")
    maximum = schema.get("project", {}).get("field_budget", {}).get("maximum", 50)
    if len(fields) > maximum:
        errors.append(f"Project defines {len(fields)} fields, exceeding budget {maximum}")
    supported_custom_types = {"text", "number", "date", "single_select", "iteration"}
    unsupported = [
        f"{field.get('name')}:{field.get('type')}"
        for field in fields
        if field.get("type") not in supported_custom_types
    ]
    if unsupported:
        errors.append(f"Unsupported GitHub custom field types: {', '.join(unsupported)}")

    expected_branches = {"intake", "development", "staging", "main"}
    actual_branches = set(promotion.get("branches", {}))
    if actual_branches != expected_branches:
        errors.append(f"Promotion branches must equal {sorted(expected_branches)}")

    thresholds = risk.get("thresholds", {})
    if thresholds.get("low", {}).get("minimum") != 0:
        errors.append("Low risk threshold must begin at zero")

    budget_names = set(budget.get("budgets", {}))
    if budget_names != {"admission", "intake", "development", "staging", "release"}:
        errors.append("CI budgets must cover all five gates")

    allocation = schema.get("capacity_allocation", {}).get("default", {})
    if sum(allocation.values()) != schema.get("capacity_allocation", {}).get("total_percent"):
        errors.append("Capacity allocation must total 100 percent")

    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1

    print(f"Blueprint valid: {len(fields)} project fields, {len(actual_branches)} promotion branches")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
