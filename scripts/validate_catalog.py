#!/usr/bin/env python3
"""Validate JSON catalog structure using only the Python standard library."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILES = ["catalog/skills.json", "catalog/components.json", "catalog/tools.json"]
failed = False
for rel in FILES:
    try:
        data = json.loads((ROOT / rel).read_text(encoding="utf-8"))
        if not isinstance(data, dict) or not isinstance(data.get("records"), list):
            raise ValueError("expected object with records array")
        ids = [x.get("id") for x in data["records"] if isinstance(x, dict)]
        if len(ids) != len(set(ids)):
            raise ValueError("duplicate record IDs")
        print(f"OK: {rel} ({len(data['records'])} records)")
    except Exception as exc:
        failed = True
        print(f"FAIL: {rel}: {exc}")
raise SystemExit(1 if failed else 0)
