#!/usr/bin/env python3
"""One-command video brief preparation: select capabilities and check prerequisites."""
import argparse
import json
import sys
from pathlib import Path

import plan_dependencies
import select_skills


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--brief", required=True, help="Complete natural-language production brief")
    parser.add_argument("--tag", action="append", default=[], help="Explicit capability tag; repeatable")
    parser.add_argument("--budget", choices=("any", "free_only"), default="any")
    parser.add_argument("--local-only", action="store_true")
    parser.add_argument("--limit", type=int, default=8)
    parser.add_argument("--agent", choices=("codex", "claude", "copilot", "opencode", "gemini"))
    parser.add_argument("--bundle", action="append", default=[], help="Acquired skill review bundle; repeatable")
    parser.add_argument("--no-probe", action="store_true")
    parser.add_argument("--output", type=Path, help="Write combined JSON report")
    args = parser.parse_args()
    if args.limit < 1:
        parser.error("--limit must be at least 1")
    try:
        selection = select_skills.build_plan(args.brief, args.tag, args.budget, args.local_only, args.limit)
        dependencies = plan_dependencies.build_report(selection, args.bundle, not args.no_probe, args.agent)
    except (ValueError, OSError, KeyError, TypeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    report = {"schema_version": "1.0.0", "selection": selection, "prerequisites": dependencies}
    rendered = json.dumps(report, indent=2, ensure_ascii=False) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
        print(f"Wrote video preparation report: {args.output}")
    else:
        print(rendered, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
