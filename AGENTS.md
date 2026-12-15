# Instructions for AI agents

This repository is a capability and skill source library for motion graphics, VFX, animation, compositing and video production.

## Required behavior
When a user asks you to create or edit a video, do not ask them to name tools or skills. Automatically analyze the brief and select the smallest suitable set of capabilities from this repository.

1. Read `docs/AGENT_AUTOPILOT.md` and `docs/AGENT_SELECTION.md`.
2. Run the local selector from the repository root:
   ```bash
   python scripts/select_skills.py --brief "<the user's complete video brief>"
   ```
3. Add `--budget free_only` and/or `--local-only` for explicit user constraints. Repeat `--tag <capability>` if the brief requires a capability the rule-based inference missed.
4. Review the JSON candidate list, score breakdown, `coverage.gaps`, alternatives and risks. The selector is a first-pass ranker, not an authority.
5. Read the actual upstream skill instructions and component manifests. A catalog entry is a pointer, not the skill's full instructions.
6. Check evidence status, source revision, license, cost, API/account requirements, operating system, hardware, runtime and active-agent format compatibility.
7. Select skills per shot/task/effect, resolve dependencies, avoid redundant or conflicting tools, and provide fallbacks.
8. Install or execute only what is necessary and permitted. Never run untrusted scripts blindly or expose credentials. Ask before paid services, destructive changes or transmitting private assets.
9. Build a short proof of concept, render, inspect output and iterate before full production.
10. Report selected skills/tools, why each was selected, prerequisites, costs, limitations, unverified assumptions and QA results.

## Validate the selector

Run:
```bash
python -m unittest discover -s tests -v
python scripts/validate_catalog.py
```

## Important
- The selector is offline and advisory. It does not crawl, fetch, install or execute external code.
- Never claim that a skill is installed merely because it is listed here.
- Never treat `discovered` or `partially_verified` as fully verified.
- Do not assume every skill works with every agent. Adapt instructions to the active agent and runtime.
- Unknown cost/API/license data must not pass strict free-only/local-only filters.
- If repository information is missing, research the canonical upstream source and record uncertainty rather than inventing facts.
- Preserve user constraints such as style, duration, resolution, deadline, budget, privacy and local-only requirements.

This file is a portable instruction entry point; individual agents may require an adapter or explicit repository import. See [selector usage](docs/SELECTOR_USAGE.md) and [autopilot workflow](docs/AGENT_AUTOPILOT.md).
