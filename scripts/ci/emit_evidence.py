#!/usr/bin/env python3
"""Emit a minimal machine-readable promotion evidence manifest."""
from __future__ import annotations

import argparse
import json
import os
from datetime import datetime, timezone
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--tier", required=True, choices=["intake", "development", "staging", "main"])
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    payload = {
        "schema_version": 1,
        "tier": args.tier,
        "repository": os.getenv("GITHUB_REPOSITORY", "local"),
        "commit": os.getenv("GITHUB_SHA", "local"),
        "run_id": os.getenv("GITHUB_RUN_ID", "local"),
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "checks": {
            "workflow_conclusion": os.getenv("JOB_STATUS", "unknown"),
            "test_summary": "attach repository-specific results",
            "security_summary": "attach repository-specific results",
            "performance_summary": "attach when applicable",
        },
        "rollback": {
            "strategy": "revert isolated squash commit",
            "validated": False,
        },
    }
    Path(args.output).write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
