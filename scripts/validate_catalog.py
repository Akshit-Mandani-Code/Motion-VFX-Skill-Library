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

# Validate the first-party Agent Skill metadata and adapter directory declarations.
try:
    skill_dir = ROOT / ".agents/skills/motion-vfx-video-producer"
    skill_file = skill_dir / "SKILL.md"
    skill_text = skill_file.read_text(encoding="utf-8").lstrip("\ufeff")
    lines = skill_text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError("SKILL.md must start with YAML frontmatter")
    try:
        closing = lines.index("---", 1)
    except ValueError as exc:
        raise ValueError("SKILL.md frontmatter closing delimiter is missing") from exc
    metadata = {}
    for line in lines[1:closing]:
        match = re.match(r"^([A-Za-z][A-Za-z0-9_-]*):\s*(.*?)\s*$", line)
        if match:
            metadata[match.group(1)] = match.group(2).strip().strip("\"'")
    if metadata.get("name") != skill_dir.name:
        raise ValueError("skill name must match its directory name")
    description = metadata.get("description", "")
    if not description or len(description) > 1024 or "<" in description or ">" in description:
        raise ValueError("skill description must be 1-1024 characters and contain no angle brackets")
    print("OK: first-party Agent Skill frontmatter")
except Exception as exc:
    report_failure("first-party Agent Skill", exc)
try:
    data = json.loads((ROOT / "adapters/agent_adapters.json").read_text(encoding="utf-8"))
    adapters = data.get("adapters") if isinstance(data, dict) else None
    if not isinstance(adapters, list) or not adapters:
        raise ValueError("expected adapters array")
    ids = [item.get("id") for item in adapters if isinstance(item, dict)]
    if len(ids) != len(set(ids)):
        raise ValueError("duplicate adapter IDs")
    for item in adapters:
        if not item.get("project_directory") or not item.get("user_directory") or not str(item.get("evidence_url", "")).startswith("https://"):
            raise ValueError(f"incomplete adapter evidence or path: {item.get('id')}")
    print(f"OK: adapters/agent_adapters.json ({len(adapters)} adapters)")
except Exception as exc:
    report_failure("adapters/agent_adapters.json", exc)

raise SystemExit(1 if failed else 0)
