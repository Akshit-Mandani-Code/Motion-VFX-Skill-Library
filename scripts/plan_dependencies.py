#!/usr/bin/env python3
"""Build a safe prerequisite and compatibility report for a selector plan.

Only fixed, read-only version/module-discovery probes are run. This script never
installs packages, reads credentials, starts services, or executes skill code.
"""
import argparse
import importlib.util
import json
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEPENDENCIES = ROOT / "catalog/dependencies.json"
TOOLS = ROOT / "catalog/tools.json"


def load_json(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"Cannot load {path.relative_to(ROOT)}: {exc}") from exc


def environment_snapshot():
    info = {
        "os": platform.platform(),
        "system": platform.system(),
        "machine": platform.machine(),
        "python": platform.python_version(),
        "python_executable": sys.executable,
        "cpu_logical_count": os.cpu_count(),
        "memory_bytes": None,
    }
    try:
        if hasattr(os, "sysconf") and "SC_PAGE_SIZE" in os.sysconf_names:
            info["memory_bytes"] = os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES")
    except (OSError, ValueError):
        pass
    return info


def run_check(check, probe=True):
    kind, name = check.get("type"), check.get("name")
    base = {"type": kind, "name": name, "purpose": check.get("purpose", "")}
    if kind == "manual":
        return {**base, "status": "manual_check_required", "version": None}
    if not probe:
        return {**base, "status": "not_checked", "version": None}
    if kind == "executable":
        path = shutil.which(name)
        if not path:
            return {**base, "status": "missing", "path": None, "version": None}
        args = check.get("version_args", [])
        # Only a catalog-authored executable name and fixed argument list are invoked.
        if not isinstance(args, list) or not all(isinstance(x, str) for x in args):
            return {**base, "status": "invalid_catalog_check", "path": path, "version": None}
        try:
            result = subprocess.run([path, *args], capture_output=True, text=True, timeout=5, check=False)
            output = (result.stdout or result.stderr).strip().splitlines()
            version = output[0][:300] if output else None
            return {**base, "status": "available" if result.returncode == 0 else "probe_failed",
                    "path": path, "version": version, "return_code": result.returncode}
        except (OSError, subprocess.TimeoutExpired) as exc:
            return {**base, "status": "probe_failed", "path": path, "version": None, "detail": str(exc)}
    if kind == "python_module":
        try:
            spec = importlib.util.find_spec(name)
            return {**base, "status": "available" if spec else "missing",
                    "path": spec.origin if spec else None, "version": None}
        except (ImportError, ValueError):
            return {**base, "status": "probe_failed", "path": None, "version": None}
    return {**base, "status": "unsupported_check_type", "version": None}


def build_report(selection, bundles=None, probe=True, agent=None):
    if not isinstance(selection, dict) or not isinstance(selection.get("selected"), list):
        raise ValueError("Selection input must be a JSON object with a selected array.")
    dep_data = load_json(DEPENDENCIES)
    tool_data = load_json(TOOLS)
    dep_index = {x["id"]: x for x in dep_data.get("records", [])}
    tool_index = {x["id"]: x for x in tool_data.get("records", [])}
    items, seen = [], set()
    for candidate in selection["selected"]:
        cid = candidate.get("id")
        if not isinstance(cid, str):
            continue
        dep = dep_index.get(cid)
        tool = tool_index.get(cid, {})
        if dep:
            items.append({"id": cid, "name": dep["name"], "kind": candidate.get("kind"),
                          "checks": [run_check(c, probe) for c in dep.get("checks", [])],
                          "install_guidance": dep.get("install_guidance"),
                          "verification_limit": dep.get("verification")})
            seen.add(cid)
        elif candidate.get("kind") == "skill":
            items.append({"id": cid, "name": candidate.get("name", cid), "kind": "skill",
                          "checks": [], "status": "unknown",
                          "note": "No structured runtime prerequisites are recorded for this skill. Inspect its upstream SKILL.md and referenced files."})
        else:
            items.append({"id": cid, "name": candidate.get("name", cid), "kind": candidate.get("kind"),
                          "checks": [], "status": "unknown",
                          "note": "No curated prerequisite record exists for this catalog item; inspect its upstream manifest and runtime requirements."})
    bundle_reports = []
    for bundle_path in bundles or []:
        path = Path(bundle_path).expanduser().resolve()
        manifest_path = path / "manifest.json"
        if not manifest_path.is_file():
            raise ValueError(f"Bundle manifest not found: {manifest_path}")
        manifest = load_json(manifest_path)
        frontmatter = manifest.get("frontmatter", {})
        bundle_reports.append({
            "skill_name": manifest.get("skill_name"),
            "source": manifest.get("source"),
            "source_path": manifest.get("source_path"),
            "commit": manifest.get("commit"),
            "trust": manifest.get("trust", "unknown"),
            "license_evidence": manifest.get("license_evidence", "unknown"),
            "license_reviewed": bool(manifest.get("license_reviewed")),
            "security_reviewed": bool(manifest.get("security_reviewed")),
            "compatibility": frontmatter.get("compatibility", "not_declared"),
            "declared_license": frontmatter.get("license", "not_declared"),
            "dependency_metadata": manifest.get("dependencies", "not_declared"),
            "note": "Bundle remains untrusted until independently reviewed; no bundle files or scripts were executed."
        })
    checks = [check for item in items for check in item.get("checks", [])]
    missing = [x for x in checks if x["status"] == "missing"]
    manual = [x for x in checks if x["status"] == "manual_check_required"]
    unresolved = [x for x in items if x.get("status") == "unknown"]
    return {
        "schema_version": "1.0.0",
        "source_selection_schema_version": selection.get("schema_version"),
        "environment": environment_snapshot(),
        "agent_target": agent or "not_specified",
        "selected_prerequisites": items,
        "acquired_skill_bundles": bundle_reports,
        "summary": {"checks_run": len(checks), "available": sum(x["status"] == "available" for x in checks),
                    "missing": len(missing), "manual_checks": len(manual), "unknown_items": len(unresolved)},
        "missing_prerequisites": missing,
        "manual_checks_required": manual,
        "unknown_prerequisites": unresolved,
        "safety": {"read_only_probes_only": True, "packages_installed": False,
                   "credentials_read": False, "skill_code_executed": False,
                   "network_access": False,
                   "note": "Only fixed local executable version checks and Python module discovery are performed. Install guidance is informational; ask before installs, paid services or credential use."}
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--selection", required=True, type=Path, help="JSON produced by select_skills.py")
    parser.add_argument("--bundle", action="append", default=[], help="Optional acquired review bundle; repeatable")
    parser.add_argument("--agent", choices=("codex", "claude", "copilot", "opencode", "gemini"), help="Target adapter to record in report")
    parser.add_argument("--no-probe", action="store_true", help="Do not inspect local executables/modules")
    parser.add_argument("--output", type=Path, help="Write JSON report to this path")
    args = parser.parse_args()
    try:
        selection = load_json(args.selection)
        report = build_report(selection, args.bundle, not args.no_probe, args.agent)
    except (ValueError, OSError, KeyError, TypeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    rendered = json.dumps(report, indent=2, ensure_ascii=False) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
        print(f"Wrote prerequisite report: {args.output}")
    else:
        print(rendered, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
