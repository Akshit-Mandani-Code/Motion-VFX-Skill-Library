#!/usr/bin/env python3
"""Rank Motion & VFX catalog records against a natural-language production brief.

Standard-library only. This tool creates a reviewable plan; it never installs or runs
third-party code. Unknown metadata is surfaced rather than silently trusted.
"""
import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOGS = {
    "skills": ROOT / "catalog/skills.json",
    "components": ROOT / "catalog/components.json",
    "tools": ROOT / "catalog/tools.json",
}

# Phrase matching is intentionally transparent and easy to extend.
RULES = {
    "video-production": [r"\bvideo\b", r"\bfilm\b", r"\bcommercial\b", r"\bpromo\b", r"\btrailer\b", r"\bexplainer\b"],
    "motion-graphics": [r"motion graphics?", r"animated titles?", r"lower thirds?", r"kinetic"],
    "kinetic-typography": [r"kinetic typography", r"animated text", r"typography", r"titles?"],
    "animation": [r"animation", r"animate", r"animated", r"motion"],
    "timeline-animation": [r"timeline", r"sequenc", r"easing", r"dom animation"],
    "2d-animation": [r"2d", r"vector", r"svg"],
    "3d-animation": [r"3d", r"three[- ]dimensional", r"cgi", r"product render", r"3d animation"],
    "3d-scenes": [r"3d", r"cgi", r"three[- ]dimensional", r"product render", r"3d scene"],
    "particles": [r"particle", r"particles", r"energy field", r"magic", r"dust"],
    "shaders": [r"shader", r"glsl", r"procedural material"],
    "compositing": [r"composit", r"green.?screen", r"keying", r"layered"],
    "tracking": [r"motion track", r"camera track", r"object track"],
    "video-frame-processing": [r"frame processing", r"computer vision", r"edge detect", r"optical flow"],
    "image-processing": [r"image processing", r"image filter", r"photo manipulation"],
    "audio": [r"audio", r"sound", r"music", r"voiceover", r"beat.?sync"],
    "captions": [r"caption", r"subtitle", r"subtitles"],
    "color": [r"color grade", r"colour grade", r"color correction", r"look development"],
    "rendering": [r"render", r"export", r"output mp4"],
    "transcoding": [r"transcod", r"encode", r"codec", r"convert video"],
    "data-visualization": [r"data visual", r"chart", r"dashboard", r"statistics", r"graph"],
    "logo-animation": [r"logo", r"brand mark"],
    "simulation": [r"simulation", r"fluid", r"smoke", r"cloth", r"rigid body"],
    "modeling": [r"model", r"3d asset", r"object"],
    "python-automation": [r"python", r"automate", r"procedural"],
    "gpu-rendering": [r"gpu", r"real.?time", r"realtime", r"shader", r"particles"],
    "webgl": [r"browser", r"webgl", r"web.?based"],
    "webgpu": [r"webgpu"],
    "scroll-driven-motion": [r"scroll", r"web page", r"website"],
    "quality-assurance": [r"quality", r"validate", r"qa", r"inspect render"],
    "storyboarding": [r"storyboard", r"shot list", r"scene plan"],
    "scene-building": [r"scene", r"shot", r"sequence"],
    "transitions": [r"transition", r"wipe", r"dissolve", r"cut"],
}

def load_catalogs():
    loaded = {}
    for kind, path in CATALOGS.items():
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            if not isinstance(data.get("records"), list):
                raise ValueError("missing records array")
            loaded[kind] = data["records"]
        except (OSError, json.JSONDecodeError, ValueError) as exc:
            raise ValueError(f"Cannot load {path.relative_to(ROOT)}: {exc}") from exc
    return loaded

def infer_requirements(brief, explicit_tags=None):
    text = brief.lower()
    tags = set(explicit_tags or [])
    evidence = {}
    for tag, patterns in RULES.items():
        hits = [p for p in patterns if re.search(p, text, re.I)]
        if hits:
            tags.add(tag)
            evidence[tag] = hits
    return sorted(tags), evidence

def record_text(record):
    fields = ("id", "name", "kind", "category", "description", "notes", "role", "capabilities", "tags")
    return " ".join(str(record.get(k, "")) for k in fields).lower()

def assess(record, kind, requirements, brief, budget, local_only):
    caps = set(record.get("capabilities", []) or [])
    tags = set(record.get("tags", []) or [])
    searchable = record_text(record)
    # Component records are often name-only/index-only; do not pretend their capabilities are audited.
    matched = sorted(tag for tag in requirements if tag in caps or tag in tags or tag.replace("-", " ") in searchable)
    if kind == "components" and record.get("manifest_audit") != "inspected":
        # Only exact/name-level evidence can give a weak candidate score.
        matched = [t for t in matched if t in caps or t in tags or t.replace("-", " ") in (record.get("name", "") + " " + record.get("id", "")).lower()]
    if not matched:
        return None
    license_text = str(record.get("license", "unknown")).lower()
    cost_text = str(record.get("cost", "unknown")).lower()
    api_text = str(record.get("api_required", "unknown")).lower()
    evidence = str(record.get("evidence_status", "unknown")).lower()
    risks = []
    if "unknown" in license_text:
        risks.append("License is unknown; inspect upstream before use.")
    if "unknown" in cost_text:
        risks.append("Cost is unknown; verify before use.")
    if "unknown" in api_text:
        risks.append("API/account requirements are unknown.")
    if evidence in ("discovered", "unknown"):
        risks.append(f"Evidence status is {evidence}; upstream audit required.")
    if record.get("manifest_audit") == "index_only":
        risks.append("Registry entry is index-only; inspect its manifest, dependencies and assets.")
    if budget == "free_only":
        if any(word in cost_text for word in ("paid", "subscription", "pro", "hosted", "unknown", "incur charges")):
            return None
    api_is_explicitly_required = bool(re.search(r"\b(required|mandatory)\b", api_text)) and not bool(re.search(r"\bno\b.{0,40}\b(api|key|account|credential)", api_text))
    if local_only and (api_is_explicitly_required or "unknown" in api_text or any(word in cost_text for word in ("hosted-only", "cloud-only"))):
        return None
    fit = min(30, round(30 * len(matched) / max(1, len(requirements))))
    evidence_score = {"verified": 15, "partially_verified": 10, "discovered": 3}.get(evidence, 0)
    # Compatibility is unknown unless the catalog explicitly says native.
    compatibility = 12 if record.get("hyperframes_compatibility") == "native" else 6
    license_score = 8 if license_text not in ("unknown", "") else 0
    cost_score = 8 if "free" in cost_text or "no charge" in cost_text else (4 if cost_text != "unknown" else 0)
    integration_score = 7 if record.get("integration") or record.get("install_command") else 3
    score = min(100, fit + compatibility + evidence_score + license_score + cost_score + integration_score)
    reason = "Matches " + ", ".join(matched) + "."
    return {
        "id": record.get("id"),
        "name": record.get("name") or record.get("registry_name") or record.get("id"),
        "kind": kind[:-1] if kind.endswith("s") else kind,
        "score": score,
        "matched_requirements": matched,
        "reason": reason,
        "source": record.get("source") or record.get("url"),
        "license": record.get("license", "unknown"),
        "cost": record.get("cost", "unknown"),
        "api_required": record.get("api_required", "unknown"),
        "hardware": record.get("hardware", "unknown"),
        "evidence_status": evidence,
        "compatibility": record.get("hyperframes_compatibility", "not_recorded"),
        "install_command": record.get("install_command"),
        "risks": risks,
    }

def build_plan(brief, tags=None, budget="any", local_only=False, limit=8):
    catalogs = load_catalogs()
    requirements, evidence = infer_requirements(brief, tags)
    candidates = []
    for kind, records in catalogs.items():
        for record in records:
            item = assess(record, kind, requirements, brief, budget, local_only)
            if item:
                candidates.append(item)
    candidates.sort(key=lambda x: (x["score"], len(x["matched_requirements"])), reverse=True)
    # Limit each catalog category independently to avoid one huge registry dominating the plan.
    selected = []
    for kind in ("skills", "tools", "components"):
        selected.extend([x for x in candidates if x["kind"] == kind[:-1]][:limit])
    selected.sort(key=lambda x: (x["score"], x["kind"] == "tool"), reverse=True)
    covered = sorted({tag for item in selected for tag in item["matched_requirements"]})
    gaps = sorted(set(requirements) - set(covered))
    return {
        "schema_version": "1.0.0",
        "selector_version": "0.1.0",
        "brief": brief,
        "constraints": {"budget": budget, "local_only": local_only},
        "requirements": [{"tag": tag, "inferred_from": evidence.get(tag, ["explicit CLI tag"])} for tag in requirements],
        "selected": selected,
        "alternatives": candidates[len(selected):len(selected) + 10],
        "coverage": {"matched": covered, "gaps": gaps},
        "execution_plan": [
            {"step": 1, "action": "Review selected candidates, licenses, source revisions and risks.", "status": "requires_agent_review"},
            {"step": 2, "action": "Inspect upstream skill instructions/manifests and pin versions.", "status": "not_started"},
            {"step": 3, "action": "Prepare a small proof-of-concept scene and render.", "status": "not_started"},
            {"step": 4, "action": "Inspect output, resolve gaps, then produce the full video.", "status": "not_started"}
        ],
        "safety": {
            "auto_install": False,
            "auto_execute": False,
            "note": "Selection is advisory. Unknown license, cost, compatibility or dependencies must be checked before installation or execution."
        }
    }

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--brief", required=True, help="Natural-language video/shot brief")
    parser.add_argument("--tag", action="append", default=[], help="Explicit requirement tag; repeatable")
    parser.add_argument("--budget", choices=("any", "free_only"), default="any")
    parser.add_argument("--local-only", action="store_true")
    parser.add_argument("--limit", type=int, default=8, help="Maximum candidates per catalog (default: 8)")
    parser.add_argument("--output", type=Path, help="Write JSON to this path instead of stdout")
    args = parser.parse_args()
    if args.limit < 1:
        parser.error("--limit must be at least 1")
    try:
        plan = build_plan(args.brief, args.tag, args.budget, args.local_only, args.limit)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 2
    rendered = json.dumps(plan, indent=2, ensure_ascii=False) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
        print(f"Wrote selection plan: {args.output}")
    else:
        print(rendered, end="")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
