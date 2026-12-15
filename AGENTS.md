# Instructions for AI agents

This repository is a capability and skill source library for motion graphics, VFX, animation, compositing and video production.

## Required behavior
When a user asks you to create or edit a video, automatically analyse the complete brief and select the smallest suitable set of capabilities. Do not make the user name tools or skills.

1. Read `docs/AGENT_AUTOPILOT.md`, `docs/AGENT_SELECTION.md` and `docs/DEPENDENCY_PLANNING.md`.
2. Run the one-command preparation workflow:
   ```bash
   python scripts/prepare_video.py --brief "<the user's complete video brief>" --output build/video-plan.json
   ```
3. Add `--budget free_only` and/or `--local-only` for explicit constraints. Repeat `--tag <capability>` for requirements that keyword inference missed. Use the full brief and add relevant inferred capabilities rather than blindly trusting keyword matches.
4. Review `selection.selected`, `selection.coverage.gaps`, alternatives, risks and prerequisite results. A missing catalog match is a research gap, not permission to improvise an unsafe dependency.
5. For external skills, use [the acquisition workflow](docs/ACQUISITION_AND_ADAPTERS.md): fetch into an untrusted review bundle, inspect all content and license evidence, then install only after explicit human review.
6. Confirm OS, hardware, runtime, dependencies, API/account requirements, costs and the active agent's official skill discovery behavior. Treat manual GPU/browser checks and unknown requirements as unresolved.
7. Map selected skills/tools to shots and production stages; avoid redundant/conflicting engines and identify a fallback for critical functions.
8. Never run untrusted scripts blindly, expose credentials, or read secrets into reports. Ask before paid services, destructive changes, package installs or transmitting private assets.
9. Build a short proof of concept, render, inspect output and iterate before full production.
10. Report selected skills/tools, why each was selected, prerequisites, costs, license caveats, limitations, unverified assumptions and actual QA results.

## Validate
```bash
python scripts/validate_catalog.py
python -m unittest discover -s tests -v
python -m py_compile scripts/*.py
python scripts/prepare_video.py --brief "Create a short 3D motion graphics video" --no-probe
```

## Important
- The selector is offline and advisory. It does not crawl the internet, fetch skills, install packages or execute third-party code.
- The preparation workflow combines selection with fixed, read-only local probes. It does not inspect credentials or validate GPU rendering, codecs, fonts, plugins, or browser features.
- The acquisition CLI supports public GitHub skill folders and five documented local agent directory mappings (Codex, Claude Code, GitHub Copilot, OpenCode and Gemini CLI). It does not support private repositories or install dependencies.
- Fetching creates an untrusted bundle. No downloaded scripts are executed.
- Installation requires explicit `--license-reviewed --security-reviewed --apply` flags and refuses unknown license evidence.
- Never claim a skill is installed merely because it is listed in the catalog.
- Never treat `discovered` or `partially_verified` as fully verified.
- Do not assume every skill works with every agent. A shared file format does not guarantee tool/runtime compatibility.
- Unknown cost/API/license data must not pass strict free-only/local-only filters.
- Preserve user constraints such as style, duration, resolution, deadline, budget, privacy and local-only requirements.

See [selector usage](docs/SELECTOR_USAGE.md), [dependency planning](docs/DEPENDENCY_PLANNING.md), [acquisition and adapters](docs/ACQUISITION_AND_ADAPTERS.md), and [autopilot workflow](docs/AGENT_AUTOPILOT.md).
