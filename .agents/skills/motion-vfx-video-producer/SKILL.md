---
name: motion-vfx-video-producer
description: Plan and produce motion graphics, VFX, animation and code-driven videos using this repository's capability catalog, automatic skill selector, dependency checks and safe skill acquisition workflow. Use when an agent is asked to create, edit, analyse or improve a video, cinematic sequence, motion graphics piece, VFX shot or animated explainer.
---

# Motion and VFX video producer

Use this repository as the production capability library. Do not make the user choose tools or skill names when their brief is sufficient. Analyse the brief, select the smallest practical tool/skill set, and explain unresolved requirements.

## Required workflow

1. Read the repository root `AGENTS.md` and the relevant guides under `docs/`.
2. From the repository root, run:
   ```bash
   python scripts/prepare_video.py --brief "<complete user brief>" --output build/video-plan.json
   ```
3. Preserve the user's budget, local-only, privacy, style, duration, aspect ratio, frame rate, resolution, deadline and delivery-format constraints. Use `--budget free_only` and/or `--local-only` only when the brief requires them. Add repeatable `--tag` hints if keyword inference misses a capability.
4. Inspect selected records, alternatives, risks and coverage gaps. Do not treat a high score or an indexed registry name as proof of quality, compatibility or license permission.
5. Map capabilities to stages/shots. Prefer one primary production engine and add specialist tools only where they add measurable value. Record fallbacks.
6. For external skills, acquire only from supported public GitHub sources with `scripts/acquire_skills.py fetch`. Treat the result as untrusted. Inspect every instruction, script, dependency, license, asset and network/credential behavior.
7. Never install unless a human has reviewed licensing and security and explicitly approves the installation command with `--license-reviewed --security-reviewed --apply`. Never run a downloaded script as part of acquisition.
8. Check prerequisites. The planner performs only fixed read-only probes; unknowns, GPU/browser capabilities, codecs, fonts, plugins, assets and credentials need separate verification. Do not read secrets into logs or reports.
9. Build a short proof-of-concept shot and render it. Inspect representative frames and audio, then iterate before the full project.
10. Deliver the project/source and requested render where possible. Report actual tool versions, selected skills, source commits, license/cost caveats, limitations and QA evidence. Distinguish planned, acquired, reviewed, installed, executed and verified states.

## Safety rules

- Do not install packages, run scripts, download arbitrary assets, call paid APIs, transmit private media or make destructive changes without user approval.
- Do not disable security controls or request that credentials be pasted into prompts.
- Public GitHub visibility is not a license. Unknown license/cost/API requirements remain unknown.
- Do not claim that the repository is exhaustive or that every listed skill works with every agent.
- Do not claim a successful render, browser test or QA check unless it actually ran and the output was inspected.
- If the current agent does not support a listed skill directory, use its official integration mechanism or provide the user the skill folder for manual import; do not invent compatibility.

## Useful references

- `docs/AGENT_AUTOPILOT.md`
- `docs/AGENT_SELECTION.md`
- `docs/DEPENDENCY_PLANNING.md`
- `docs/ACQUISITION_AND_ADAPTERS.md`
- `examples/README.md`
- `THIRD_PARTY_NOTICES.md`
