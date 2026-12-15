#!/usr/bin/env python3
"""Rank Motion & VFX catalog records against a natural-language production brief.

Uses only the Python standard library. Produces a reviewable plan and never installs
packages, downloads assets, or executes third-party code.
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

RULES = {
    "video-production": [r"\bvideo\b", r"\bfilm\b", r"\bcommercial\b", r"\bpromo\b", r"\btrailer\b", r"\bexplainer\b"],
    "motion-graphics": [r"motion graphics?", r"lower thirds?", r"kinetic"],
    "kinetic-typography": [r"kinetic typography", r"animated text", r"typography", r"titles?"],
    "animation": [r"animation", r"animate", r"animated", r"motion"],
    "timeline-animation": [r"timeline", r"sequenc", r"easing", r"dom animation"],
    "2d-animation": [r"\b2d\b", r"vector", r"svg"],
    "3d-animation": [r"\b3d\b", r"three[- ]dimensional", r"cgi", r"product render"],
    "3d-scenes": [r"\b3d\b", r"cgi", r"three[- ]dimensional", r"product render", r"3d scene"],
    "particles": [r"particle", r"energy field", r"magic", r"dust"],
    "shaders": [r"shader", r"glsl", r"procedural material"],
    "compositing": [r"composit", r"green.?screen", r"keying", r"layered"],
    "tracking": [r"motion track", r"camera track", r"object track"],
    "video-frame-processing": [r"frame processing", r"computer vision", r"edge detect", r"optical flow"],
    "image-processing": [r"image processing", r"image filter", r"photo manipulation"],
    "audio": [r"audio", r"sound", r"music", r"voiceover", r"beat.?sync"],
    "captions": [r"caption", r"subtitle"],
    "color": [r"color grade", r"colour grade", r"color correction", r"look development"],
    "rendering": [r"render", r"export", r"output mp4"],
    "transcoding": [r"transcod", r"encode", r"codec", r"convert video"],
    "data-visualization": [r"data visual", r"chart", r"dashboard", r"statistics", r"graph"],
    "logo-animation": [r"logo", r"brand mark"],
    "simulation": [r"simulation", r"fluid", r"smoke", r"cloth", r"rigid body"],
    "modeling": [r"model", r"3d asset", r"object"],
    "python-automation": [r"python", r"automate", r"procedural"],
    "gpu-rendering": [r"gpu", r"real.?time", r"shader", r"particles"],
    "webgl": [r"browser", r"webgl", r"web.?based"],
    "webgpu": [r"webgpu"],
    "scroll-driven-motion": [r"scroll", r"web page", r"website"],
    "quality-assurance": [r"quality", r"validate", r"\bqa\b", r"inspect render"],
    "storyboarding": [r"storyboard", r"shot list", r"scene plan"],
    "scene-building": [r"scene", r"shot", r"sequence"],
    "transitions": [r"transition", r"wipe", r"dissolve", r"cut"],
}


def load_catalogs():
    loaded = {}
    for kind, path in CATALOGS.items():
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            if not isinstance(data, dict) or not isinstance(data.get("records"), list):
                raise ValueError("expected an object with a records array")
            loaded[kind] = [r for r in data["records"] if isinstance(r, dict)]
        except (OSError, json.JSONDecodeError, ValueError) as exc:
            raise ValueError(f"Cannot load {path.relative_to(ROOT)}: {exc}") from exc
    return loaded


def infer_requirements(brief, explicit_tags=None):
    text = brief.lower()
    tags = set(explicit_tags or [])
    evidence = {}
    for tag, patterns in RULES.items():
        hits = [pattern for pattern in patterns if re.search(pattern, text, re.I)]
        if hits:
            tags.add(tag)
            evidence[tag] = hits
    for tag in explicit_tags or []:
        evidence.setdefault(tag, ["explicit CLI tag"])
    return sorted(tags), evidence


def _compatibility_score(record):
    value = str(record.get("hyperframes_compatibility", "")).lower()
    return {"native": 10, "candidate": 5, "untested": 2}.get(value, 0)


def assess(record, kind, requirements, brief="", budget="any", local_only=False):
    capabilities = set(record.get("capabilities", []) or [])
    tags = set(record.get("tags", []) or [])
    matched = sorted(tag for tag in requirements if tag in capabilities or tag in tags)

    # Registry records without inspected manifests may only match explicit tags,
    # not speculative text inferred from a component's display name.
    if kind == "components" and record.get("manifest_audit") != "inspected":
        matched = sorted(tag for tag in requirements if tag in capabilities or tag in tags)
    if not matched:
        return None

    license_text = str(record.get("license", "unknown")).lower()
    cost_text = str(record.get("cost", "unknown")).lower()
    api_text = str(record.get("api_required", "unknown")).lower()
    evidence = str(record.get("evidence_status", "unknown")).lower()
    risks = []

    if license_text in ("", "unknown", "none"):
        risks.append("License is unknown; inspect upstream before use.")
    if cost_text in ("", "unknown", "none"):
        risks.append("Cost is unknown; verify before use.")
    if api_text in ("", "unknown", "none"):
        risks.append("API/account requirements are unknown.")
    if evidence in ("discovered", "unknown"):
        risks.append(f"Evidence status is {evidence}; upstream audit required.")
    if record.get("manifest_audit") == "index_only":
        risks.append("Registry entry is index-only; inspect its manifest, dependencies and assets.")

    # Conservative hard filters: unknown cost/API status does not pass a strict constraint.
    if budget == "free_only":
        if cost_text in ("", "unknown", "none") or any(
            word in cost_text for word in ("paid", "subscription", "pro", "hosted", "incur charges")
        ):
            return None
        if not any(word in cost_text for word in ("free", "no charge", "open source", "open-source")):
            return None
    if local_only:
        if api_text in ("", "unknown", "none"):
            return None
        if re.search(r"\b(required|mandatory)\b", api_text) and not re.search(
            r"\bno\b.{0,50}\b(api|key|account|credential)", api_text
        ):
            return None
        if any(word in cost_text for word in ("hosted-only", "cloud-only")):
            return None

    capability_fit = round(30 * len(matched) / max(1, len(requirements)))
    evidence_score = {"verified": 15, "partially_verified": 10, "discovered": 3}.get(evidence, 0)
    license_score = 15 if license_text not in ("", "unknown", "none") else 0
    cost_score = 10 if any(word in cost_text for word in ("free", "no charge", "open source", "open-source")) else (5 if cost_text not in ("", "unknown", "none") else 0)
    api_score = 5 if api_text not in ("", "unknown", "none") else 0
    integration_score = 10 if record.get("integration") or record.get("install_command") else 5
    compatibility_score = _compatibility_score(record)
    score = min(100, capability_fit + evidence_score + license_score + cost_score + api_score + integration_score + compatibility_score)

    return {
        "id": record.get("id"),
        "name": record.get("name") or record.get("registry_name") or record.get("id"),
        "kind": kind[:-1] if kind.endswith("s") else kind,
        "score": score,
        "score_breakdown": {
            "capability_fit": capability_fit,
            "evidence": evidence_score,
            "license": license_score,
            "cost": cost_score,
            "api_independence": api_score,
            "integration": integration_score,
            "recorded_hyperframes_compatibility": compatibility_score,
        },
        "matched_requirements": matched,
        "reason": "Matches " + ", ".join(matched) + ".",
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


def _select_minimal(candidates, requirements, limit):
    """Greedy set cover: prefer new requirement coverage, then evidence score."""
    remaining = list(candidates)
    selected = []
    covered = set()
    counts = {"skill": 0, "tool": 0, "component": 0}
    maxima = {"skill": limit, "tool": limit, "component": limit}

    while remaining:
        eligible = [c for c in remaining if counts.get(c["kind"], 0) < maxima.get(c["kind"], limit)]
        if not eligible:
            break
        ranked = []
        for candidate in eligible:
            new = set(candidate["matched_requirements"]) - covered
            # Coverage gain dominates small score differences; no redundant records are selected.
            utility = len(new) * 100 + candidate["score"]
            ranked.append((utility, candidate["score"], candidate))
        utility, _, best = max(ranked, key=lambda item: (item[0], item[1], item[2]["id"] or ""))
        remaining.remove(best)
        if not (set(best["matched_requirements"]) - covered):
            break
        selected.append(best)
        covered.update(best["matched_requirements"])
        counts[best["kind"]] = counts.get(best["kind"], 0) + 1
        if covered >= set(requirements):
            break
    return selected


def build_plan(brief, tags=None, budget="any", local_only=False, limit=8):
    catalogs = load_catalogs()
    requirements, evidence = infer_requirements(brief, tags)
    candidates = []
    for kind, records in catalogs.items():
        for record in records:
            item = assess(record, kind, requirements, brief, budget, local_only)
            if item:
                candidates.append(item)
    candidates.sort(key=lambda item: (item["score"], item["id"] or ""), reverse=True)

    selected = _select_minimal(candidates, requirements, limit)
    selected_ids = {item["id"] for item in selected}
    alternatives = [item for item in candidates if item["id"] not in selected_ids][:10]
    covered = sorted({tag for item in selected for tag in item["matched_requirements"]})
    gaps = sorted(set(requirements) - set(covered))

    return {
        "schema_version": "1.0.0",
        "selector_version": "0.2.0",
        "brief": brief,
        "constraints": {"budget": budget, "local_only": local_only, "max_per_catalog": limit},
        "requirements": [{"tag": tag, "inferred_from": evidence.get(tag, [])} for tag in requirements],
        "selected": selected,
        "alternatives": alternatives,
        "coverage": {"matched": covered, "gaps": gaps},
        "execution_plan": [
            {"step": 1, "action": "Review selected candidates, licenses, source revisions and risks.", "status": "requires_agent_review"},
            {"step": 2, "action": "Inspect upstream skill instructions/manifests, dependencies and agent compatibility; pin versions.", "status": "not_started"},
            {"step": 3, "action": "Prepare and render a representative proof of concept.", "status": "not_started"},
            {"step": 4, "action": "Inspect output, resolve gaps, then produce and QA the full video.", "status": "not_started"},
        ],
        "safety": {
            "auto_install": False,
            "auto_execute": False,
            "network_access": False,
            "note": "Offline advisory selection only. Verify unknown license, cost, compatibility, dependencies and agent format before installation or execution.",
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--brief", required=True, help="Natural-language video/shot brief")
    parser.add_argument("--tag", action="append", default=[], help="Explicit requirement tag; repeatable")
    parser.add_argument("--budget", choices=("any", "free_only"), default="any")
    parser.add_argument("--local-only", action="store_true")
    parser.add_argument("--limit", type=int, default=8, help="Maximum selected candidates per catalog")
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
