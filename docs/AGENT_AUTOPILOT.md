# Automatic skill selection and execution

## Goal
The user describes the desired result in natural language. The agent infers production requirements, selects a minimal set of capabilities and tools from this library, and executes a reviewed workflow without requiring the user to know skill names.

## 1. Parse the brief
Extract deliverable, story, audience, tone, visual language, shot structure, duration, aspect ratio, resolution, frame rate, audio, inputs, deadline, budget, privacy, OS, hardware, API and license constraints. Choose reversible defaults for nonessential missing details; ask only when ambiguity blocks safe or useful execution.

## 2. Infer capability tags
The CLI uses transparent phrase rules in `scripts/select_skills.py`. It currently recognizes video production, motion graphics, typography, 2D/3D animation, particles, shaders, compositing, tracking, image/video processing, audio, captions, color, rendering, transcoding, charts, simulations, modeling, browser graphics, QA, storyboarding and transitions. Extend the rules as the taxonomy grows. Use repeatable `--tag` arguments for requirements the rule-based inference misses.

## 3. Run the machine-readable selector
From the repository root, use the combined preparation workflow:
```bash
python scripts/prepare_video.py --brief "<complete user brief>" --output build/video-plan.json
```
Optional constraints and hints:
```bash
python scripts/prepare_video.py --brief "<brief>" --budget free_only --local-only --agent codex
python scripts/prepare_video.py --brief "<brief>" --tag kinetic-typography --tag compositing
```
The combined command runs the selector and read-only prerequisite probes. Use `--no-probe` to skip local checks. The standalone `scripts/select_skills.py` remains available when only a capability selection is needed.

## 4. Interpret selection and scoring
The selector applies conservative filters, ranks matching records and uses a greedy coverage pass to prefer a smaller set covering distinct requirements. It reports score breakdowns, risks, alternatives and coverage gaps.

The score is a ranking aid, not a probability or quality guarantee. Its current maximum is 95 points: capability fit (30), evidence (15), known license (15), cost metadata (10), API metadata (5), integration evidence (10), and explicitly recorded HyperFrames compatibility (10). Missing metadata earns no points. HyperFrames compatibility is not a claim of compatibility with every agent.

`--budget free_only` excludes unknown or potentially paid costs. `--local-only` excludes unknown API/account requirements and known mandatory API/cloud dependencies. These are intentionally conservative.

## 5. Verify candidates before use
The catalogs are indexes, not executable skill payloads. Follow each selected source and inspect actual skill instructions, component manifests, dependencies, version requirements, install commands, licenses, assets, security and agent-format compatibility. Check the active OS, hardware, runtime, storage, API keys and usage charges. Pin versions/commits where practical.

## 6. Build the minimum complete workflow
Choose one primary production engine where possible, then only specialized capabilities needed for particular shots/effects and shared ingest, compositing, audio, delivery and QA utilities. Avoid redundant or conflicting engines. Map selections to shots and provide a fallback for critical functions.

## 7. Execute safely
The selector does not install, execute, download or make network requests. Inspect scripts before running them; isolate untrusted code; never expose credentials. Ask before paid services, destructive changes, transmitting private assets, telemetry or account-linked usage events. Respect opt-outs. Adapt upstream instructions to the active agent only after confirming its skill format.

## 8. Prove and validate
Render a short representative proof first. Check visual consistency, typography, motion, dimensions, frame rate, duration, codec, alpha, audio sync/loudness, missing assets/fonts/plugins, render errors and user constraints. Inspect representative frames and the final output before delivery.

## 9. Report honestly
Distinguish selected, inspected, installed, executed and verified. Report chosen records and roles, coverage gaps, rejected alternatives where useful, prerequisites, cost/license/API/hardware risks, fallback and QA status.

## Safety contract
The generated JSON includes `auto_install=false`, `auto_execute=false` and `network_access=false`. These must remain false unless a separately designed, permission-gated acquisition/execution system is implemented and reviewed.

See [selector usage](SELECTOR_USAGE.md), [dependency planning](DEPENDENCY_PLANNING.md), [selection report schema](../templates/selection_report.schema.json), [combined report schema](../templates/video_preparation_report.schema.json) and [agent entry instructions](../AGENTS.md).
