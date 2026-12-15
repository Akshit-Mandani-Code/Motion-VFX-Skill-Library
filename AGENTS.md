# Instructions for AI agents

This repository is a capability and skill source library for motion graphics, VFX, animation, compositing and video production.

## Required behavior
When a user asks you to create or edit a video, do not ask them to name tools or skills. Automatically analyze the brief and select the smallest suitable set of capabilities from this repository.

1. Read `docs/AGENT_AUTOPILOT.md` and `docs/AGENT_SELECTION.md`.
2. Run the local selector:
   ```bash
   python scripts/select_skills.py --brief "<the user's complete video brief>"
   ```
3. Add `--budget free_only` and/or `--local-only` for explicit constraints. Repeat `--tag <capability>` if inference missed a requirement.
4. Review scores, `coverage.gaps`, alternatives and risks.
5. For a selected external skill, use [the acquisition workflow](docs/ACQUISITION_AND_ADAPTERS.md): fetch to an untrusted review bundle, inspect source and license, then install only after explicit review.
6. Check OS, hardware, runtime, dependencies, API/account requirements, costs and active-agent compatibility.
7. Select skills per shot/task/effect, resolve dependencies, avoid redundant/conflicting tools, and provide fallbacks.
8. Never run untrusted scripts blindly or expose credentials. Ask before paid services, destructive changes or transmitting private assets.
9. Build a short proof of concept, render, inspect output and iterate before full production.
10. Report selected skills/tools, why each was selected, prerequisites, costs, limitations, unverified assumptions and QA results.

## Validate
```bash
python scripts/validate_catalog.py
python -m unittest discover -s tests -v
python -m py_compile scripts/*.py
```

## Important
- The selector is offline and advisory. It does not fetch or install external code.
- The acquisition CLI supports public GitHub skill folders and three documented local agent directory layouts. It does not support private repositories or install dependencies.
- Fetching creates an untrusted bundle. No downloaded scripts are executed.
- Installation requires explicit `--license-reviewed --security-reviewed --apply` flags and refuses unknown license evidence.
- Never claim a skill is installed merely because it is listed in the catalog.
- Never treat `discovered` or `partially_verified` as fully verified.
- Do not assume every skill works with every agent. A shared file format does not guarantee tool/runtime compatibility.
- Unknown cost/API/license data must not pass strict free-only/local-only filters.
- Preserve user constraints such as style, duration, resolution, deadline, budget, privacy and local-only requirements.

See [selector usage](docs/SELECTOR_USAGE.md), [acquisition and adapters](docs/ACQUISITION_AND_ADAPTERS.md), and [autopilot workflow](docs/AGENT_AUTOPILOT.md).
