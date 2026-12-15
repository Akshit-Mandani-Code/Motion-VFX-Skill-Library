#!/usr/bin/env python3
"""Validate catalog JSON and safe prerequisite probe definitions."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOGS = ["catalog/skills.json", "catalog/components.json", "catalog/tools.json"]
failed = False
catalog_ids = set()

def report_failure(label, exc):
    global failed
    failed = True
    print(f"FAIL: {label}: {exc}")

for rel in CATALOGS:
    try:
        data = json.loads((ROOT / rel).read_text(encoding="utf-8"))
        if not isinstance(data, dict) or not isinstance(data.get("records"), list):
            raise ValueError("expected object with records array")
        ids = [x.get("id") for x in data["records"] if isinstance(x, dict)]
        if any(not isinstance(x, str) or not x for x in ids):
            raise ValueError("every record must have a non-empty string id")
        if len(ids) != len(set(ids)):
            raise ValueError("duplicate record IDs")
        catalog_ids.update(ids)
        print(f"OK: {rel} ({len(data['records'])} records)")
    except Exception as exc:
        report_failure(rel, exc)

try:
    data = json.loads((ROOT / "catalog/dependencies.json").read_text(encoding="utf-8"))
    records = data.get("records") if isinstance(data, dict) else None
    if not isinstance(records, list):
        raise ValueError("expected object with records array")
    ids = [x.get("id") for x in records if isinstance(x, dict)]
    if len(ids) != len(set(ids)):
        raise ValueError("duplicate dependency record IDs")
    for record in records:
        if record.get("id") not in catalog_ids:
            raise ValueError(f"dependency record references unknown catalog id: {record.get('id')}")
        for check in record.get("checks", []):
            kind, name = check.get("type"), check.get("name")
            if kind not in ("executable", "python_module", "manual") or not isinstance(name, str) or not name:
                raise ValueError(f"invalid probe definition in {record.get('id')}")
            if kind == "executable":
                if not re.fullmatch(r"[A-Za-z0-9_.+-]+", name):
                    raise ValueError(f"unsafe executable name in {record.get('id')}: {name}")
                args = check.get("version_args", [])
                if not isinstance(args, list) or not all(isinstance(arg, str) and len(arg) < 100 for arg in args):
                    raise ValueError(f"invalid fixed version args in {record.get('id')}")
    print(f"OK: catalog/dependencies.json ({len(records)} prerequisite records)")
except Exception as exc:
    report_failure("catalog/dependencies.json", exc)

raise SystemExit(1 if failed else 0)
