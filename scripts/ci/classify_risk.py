#!/usr/bin/env python3
"""Deterministic starter risk classifier for changed paths and change size."""
from __future__ import annotations

import argparse
import fnmatch
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

import yaml


@dataclass(frozen=True)
class RiskResult:
    score: int
    level: str
    reasons: tuple[str, ...]


def level_for_score(score: int) -> str:
    if score >= 60:
        return "critical"
    if score >= 35:
        return "high"
    if score >= 15:
        return "medium"
    return "low"


def classify(paths: Iterable[str], changed_lines: int, policy: dict) -> RiskResult:
    score = int(policy.get("base_score", 0))
    reasons: list[str] = []
    path_list = list(paths)

    for rule in policy.get("path_rules", []):
        pattern = rule["glob"]
        matches = [p for p in path_list if fnmatch.fnmatch(p, pattern)]
        if matches:
            points = int(rule["points"])
            score += points
            reasons.append(f"+{points} {rule['reason']}: {', '.join(matches[:5])}")

    if len(path_list) > 50:
        score += 20
        reasons.append("+20 more than 50 changed files")
    if changed_lines > 1000:
        score += 20
        reasons.append("+20 more than 1000 changed lines")
    elif changed_lines > 300:
        score += 10
        reasons.append("+10 more than 300 changed lines")

    return RiskResult(score=score, level=level_for_score(score), reasons=tuple(reasons))


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--policy", default=".github/policies/risk-rules.yml")
    parser.add_argument("--paths-file", required=True, help="One changed path per line")
    parser.add_argument("--changed-lines", type=int, required=True)
    args = parser.parse_args()

    policy = yaml.safe_load(Path(args.policy).read_text(encoding="utf-8"))
    paths = [line.strip() for line in Path(args.paths_file).read_text(encoding="utf-8").splitlines() if line.strip()]
    result = classify(paths, args.changed_lines, policy)
    print(json.dumps({"score": result.score, "level": result.level, "reasons": result.reasons}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
