#!/usr/bin/env python3
"""Idempotently create supported GitHub Project custom fields from the schema.

Requires GitHub CLI authentication with permission to manage the target Project.
The default mode is dry-run; use --apply to perform GraphQL mutations.
"""
from __future__ import annotations

import argparse
import json
import subprocess
from datetime import date
from pathlib import Path
from typing import Any

import yaml

COLOR_CYCLE = [
    "GRAY", "BLUE", "GREEN", "YELLOW", "ORANGE",
    "RED", "PINK", "PURPLE"
]
TYPE_MAP = {
    "text": "TEXT",
    "number": "NUMBER",
    "date": "DATE",
    "single_select": "SINGLE_SELECT",
    "iteration": "ITERATION",
}


def gh_graphql(query: str, variables: dict[str, Any]) -> dict[str, Any]:
    command = ["gh", "api", "graphql", "--input", "-"]
    request = json.dumps({"query": query, "variables": variables})
    completed = subprocess.run(
        command, input=request, check=True, text=True, capture_output=True
    )
    return json.loads(completed.stdout)


def existing_field_names(project_id: str) -> set[str]:
    query = """
    query($project: ID!) {
      node(id: $project) {
        ... on ProjectV2 {
          fields(first: 100) {
            nodes { ... on ProjectV2FieldCommon { name } }
          }
        }
      }
    }
    """
    result = gh_graphql(query, {"project": project_id})
    nodes = result["data"]["node"]["fields"]["nodes"]
    return {node["name"] for node in nodes if node and node.get("name")}


def field_input(project_id: str, field: dict[str, Any], iteration_start: str) -> dict[str, Any]:
    field_type = field["type"]
    if field_type not in TYPE_MAP:
        raise ValueError(f"Unsupported custom field type {field_type!r} for {field['name']}")

    payload: dict[str, Any] = {
        "projectId": project_id,
        "name": field["name"],
        "dataType": TYPE_MAP[field_type],
    }
    if field_type == "single_select":
        payload["singleSelectOptions"] = [
            {
                "name": option,
                "description": option,
                "color": COLOR_CYCLE[index % len(COLOR_CYCLE)],
            }
            for index, option in enumerate(field.get("options", []))
        ]
    elif field_type == "iteration":
        payload["iterationConfiguration"] = {
            "startDate": iteration_start,
            "duration": int(field["duration_days"]),
            "iterations": [],
        }
    return payload


def create_field(payload: dict[str, Any]) -> None:
    mutation = """
    mutation($input: CreateProjectV2FieldInput!) {
      createProjectV2Field(input: $input) {
        projectV2Field { ... on ProjectV2FieldCommon { id name } }
      }
    }
    """
    gh_graphql(mutation, {"input": payload})


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--project-id", required=True)
    parser.add_argument("--schema", default=".github/project-schema.yml")
    parser.add_argument("--iteration-start", default=date.today().isoformat())
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--apply", action="store_true")
    mode.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    schema = yaml.safe_load(Path(args.schema).read_text(encoding="utf-8"))
    fields = schema["fields"]
    existing = existing_field_names(args.project_id) if args.apply else set()

    plan = []
    for field in fields:
        if field["name"] in existing:
            plan.append({"name": field["name"], "action": "skip-existing"})
            continue
        payload = field_input(args.project_id, field, args.iteration_start)
        plan.append({"name": field["name"], "action": "create", "input": payload})
        if args.apply:
            create_field(payload)

    print(json.dumps({"mode": "apply" if args.apply else "dry-run", "plan": plan}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
