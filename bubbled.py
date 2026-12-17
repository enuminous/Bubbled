"""Bubbled: minimal reference model for situated, provenance-bearing claims.

This module validates record structure and selected ledger invariants. It does
not establish truth, completeness, reviewer independence, or membrane attainment.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path
from typing import Any

STATUSES = {"PASS", "FAIL", "UNRESOLVED", "NOT_TESTED", "NOT_APPLICABLE"}
REQUIRED = {"id", "claim", "bubble_id", "status", "scope", "assumptions",
            "evidence", "limitations", "created_at", "source"}
LEDGER_REQUIRED = {"schema_version", "ledger_id", "records"}

def validate_record(record: Any) -> list[str]:
    errors: list[str] = []
    if not isinstance(record, dict):
        return ["record must be an object"]
    missing = sorted(REQUIRED - record.keys())
    if missing:
        errors.append("missing required fields: " + ", ".join(missing))
        return errors
    for field in ("id", "claim", "bubble_id", "scope", "created_at", "source"):
        if not isinstance(record[field], str) or not record[field].strip():
            errors.append(f"{field} must be a non-empty string")
    if record["status"] not in STATUSES:
        errors.append(f"status must be one of {sorted(STATUSES)}")
    for field in ("assumptions", "evidence", "limitations"):
        if not isinstance(record[field], list):
            errors.append(f"{field} must be an array")
    if "parents" in record and not isinstance(record["parents"], list):
        errors.append("parents must be an array when present")
    if "reviewer_dependencies" in record and not isinstance(record["reviewer_dependencies"], list):
        errors.append("reviewer_dependencies must be an array when present")
    return errors

def validate_ledger(ledger: Any) -> list[str]:
    if not isinstance(ledger, dict):
        return ["ledger must be an object"]
    errors = [f"missing ledger field: {k}" for k in sorted(LEDGER_REQUIRED - ledger.keys())]
    if errors:
        return errors
    if not isinstance(ledger["schema_version"], str) or not ledger["schema_version"]:
        errors.append("schema_version must be a non-empty string")
    if not isinstance(ledger["ledger_id"], str) or not ledger["ledger_id"]:
        errors.append("ledger_id must be a non-empty string")
    if not isinstance(ledger["records"], list):
        return errors + ["records must be an array"]
    seen: set[str] = set()
    for index, record in enumerate(ledger["records"]):
        for err in validate_record(record):
            errors.append(f"records[{index}]: {err}")
        if isinstance(record, dict) and isinstance(record.get("id"), str):
            rid = record["id"]
            if rid in seen:
                errors.append(f"duplicate record id: {rid}")
            seen.add(rid)
    for index, record in enumerate(ledger["records"]):
        if not isinstance(record, dict):
            continue
        for parent in record.get("parents", []):
            if parent not in seen:
                errors.append(f"records[{index}]: unknown parent id: {parent}")
    return errors

def main() -> int:
    parser = argparse.ArgumentParser(description="Validate a Bubbled JSON ledger.")
    parser.add_argument("command", choices=["validate"])
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.file.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}")
        return 2
    errors = validate_ledger(data)
    if errors:
        print("FAIL")
        for error in errors:
            print(f"- {error}")
        return 1
    print("PASS — structure and declared ledger invariants only; not truth or completeness.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
