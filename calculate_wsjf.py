#!/usr/bin/env python3
"""Calculate a normalized WSJF score from four relative estimates."""
from __future__ import annotations

import argparse
import json


def bounded(value: float, name: str) -> float:
    if not 1 <= value <= 10:
        raise ValueError(f"{name} must be between 1 and 10")
    return value


def calculate(business_value: float, time_criticality: float,
              risk_reduction: float, job_size: float) -> float:
    values = [
        bounded(business_value, "business_value"),
        bounded(time_criticality, "time_criticality"),
        bounded(risk_reduction, "risk_reduction"),
        bounded(job_size, "job_size"),
    ]
    return round(sum(values[:3]) / values[3], 3)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--business-value", type=float, required=True)
    parser.add_argument("--time-criticality", type=float, required=True)
    parser.add_argument("--risk-reduction", type=float, required=True)
    parser.add_argument("--job-size", type=float, required=True)
    args = parser.parse_args()
    score = calculate(args.business_value, args.time_criticality,
                      args.risk_reduction, args.job_size)
    print(json.dumps({"wsjf_score": score}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
