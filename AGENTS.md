# Instructions for AI agents

This repository is a capability and skill source library for motion graphics, VFX, animation, compositing and video production.

## Required behavior
When a user asks you to create or edit a video, do not ask them to name tools or skills. Automatically analyze the brief and select the smallest suitable set of capabilities from this repository.

1. Read `docs/AGENT_AUTOPILOT.md` and `docs/AGENT_SELECTION.md`.
2. Inspect relevant records in `catalog/skills.json`, `catalog/components.json` and `catalog/tools.json`.
3. Read the actual upstream skill instructions and dependencies before using a skill. A catalog entry is a pointer, not the skill's full instructions.
4. Check evidence status, source revision, license, cost, API/account requirements, operating system, hardware, runtime and agent-format compatibility.
5. Prefer local/free, maintained and verified options when they meet the quality requirements. Do not automatically reject paid options if the brief requires a capability unavailable locally; disclose the trade-off.
6. Select skills per shot/task/effect, resolve dependencies, avoid redundant or conflicting tools, and provide fallbacks.
7. Install or execute only what is necessary and permitted. Never run untrusted scripts blindly or expose credentials.
8. Build a short proof of concept, render, inspect output and iterate before full production.
9. Report selected skills/tools, why each was selected, prerequisites, costs, limitations, unverified assumptions and QA results.

## Important
- Never claim that a skill is installed merely because it is listed here.
- Never treat `discovered` or `partially_verified` as fully verified.
- Do not assume every skill works with every agent. Adapt instructions to the active agent and runtime.
- If repository information is missing, research the canonical upstream source and record uncertainty rather than inventing facts.
- Preserve user constraints such as style, duration, resolution, deadline, budget, privacy and local-only requirements.

This file is a portable instruction entry point; individual agents may require an adapter or explicit repository import.

## Automatic selector
Before manually choosing catalog records for a video brief, run:

```bash
python scripts/select_skills.py --brief "<the user's complete video brief>"
```

Use `--budget free_only`, `--local-only`, and repeatable `--tag <capability>` when the user has stated those constraints. Review `coverage.gaps`, candidate risks and alternatives. The selector is a first-pass ranker, not an authority: verify upstream manifests/instructions, licenses, costs, dependencies and agent compatibility before use. It never installs or executes candidates.
