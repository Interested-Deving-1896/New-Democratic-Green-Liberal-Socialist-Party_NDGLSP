#!/usr/bin/env python3
"""Validate the NDGLSP project profile without authorizing operational activity."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator


def validate(profile: object, schema: object) -> list[str]:
    validator = Draft202012Validator(schema)
    errors = []
    for error in sorted(validator.iter_errors(profile), key=lambda item: list(map(str, item.path))):
        location = ".".join(str(part) for part in error.absolute_path) or "<root>"
        errors.append(f"{location}: {error.message}")
    if isinstance(profile, dict):
        workstreams = profile.get("workstreams", [])
        if isinstance(workstreams, list):
            ids = [item.get("id") for item in workstreams if isinstance(item, dict)]
            if len(ids) != len(set(ids)):
                errors.append("workstreams must have unique ids")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profile", default="config/fsa-project-profile.yml")
    parser.add_argument("--schema", default="schemas/ndglsp-project-profile.schema.json")
    args = parser.parse_args()
    try:
        profile = yaml.safe_load(Path(args.profile).read_text(encoding="utf-8"))
        schema = json.loads(Path(args.schema).read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError, yaml.YAMLError) as exc:
        print(f"Unable to read project profile: {exc}", file=sys.stderr)
        return 2
    errors = validate(profile, schema)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print("NDGLSP project profile valid; validation does not approve policy or authorize operations.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
