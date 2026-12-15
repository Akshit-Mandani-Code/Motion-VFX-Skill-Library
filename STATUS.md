# Status

Initialized: 2026-12-15.

## Research completed
- Inspected official HyperFrames README, skills guide, repository LICENSE and live registry manifest.
- Indexed all 456 registry entries: 210 blocks, 238 components and 8 examples.
- Individually inspected six representative HyperFrames block manifests.
- Recorded ten published HyperFrames skill names and install/update behavior.
- Added an ecosystem tool catalog covering Blender, OpenCV, FFmpeg, Three.js, GSAP, WebGL and WebGPU.
- Recorded primary-source license and integration caveats where inspected.

## Current evidence
- HyperFrames: registry index complete; six individual block manifests inspected.
- Blender: Python API and project license/capabilities inspected; practical script and render test pending.
- OpenCV: upstream repository/license inspected; module and codec dependency audit pending.
- FFmpeg: official license guidance inspected; binary/build configuration and codec audit pending.
- Three.js: upstream README and MIT license inspected; WebGPU/WebGL examples and addon audit pending.
- GSAP: official Standard No Charge License inspected; commercial use is permitted subject to restrictions, including a restriction on competing visual no-code animation builders. The browser example pins GSAP 3.15.1.
- WebGL/WebGPU: candidate records exist; browser/device compatibility matrix still needed.
- Community skill repositories: detailed audits pending.

## Implementation examples added
- Added runnable starter examples for Blender, Three.js, FFmpeg, OpenCV and GSAP under `examples/`.
- Blender script creates a procedural orbital scene and renders a PNG preview through background mode.
- Three.js example creates an animated procedural particle field.
- FFmpeg example scales, pads, grades and fades in video/audio; output codec availability depends on the installed build.
- OpenCV example decodes frames, applies Canny edge detection and writes an MP4 preview; writer codec availability is environment-dependent.
- GSAP example demonstrates a replayable browser timeline.
- Static source review only. No Blender render, browser execution, FFmpeg transcode or OpenCV encode was run in this environment. Runtime status remains not_run.

## Selector implementation
- Added `scripts/select_skills.py`, a standard-library CLI that infers capability tags, applies conservative free-only/local-only filters, ranks records and uses greedy coverage selection to avoid unnecessary duplicate candidates.
- Selector output includes score breakdowns, sources, license/cost/API/hardware metadata, risks, alternatives, coverage gaps and a staged execution plan.
- Added `templates/selection_report.schema.json`, `docs/SELECTOR_USAGE.md` and unit tests covering inference, strict filters, unknown metadata, index-only component warnings, redundancy avoidance and the safety contract.
- Updated `AGENTS.md` and the autopilot workflow so compatible agents are instructed to run the selector before selecting skills.
- Safety defaults: offline; no auto-install; no auto-execution.
- The updated tests have not yet been executed in a Python runtime in this session. After cloning, run `python -m unittest discover -s tests -v`, `python scripts/validate_catalog.py` and the example CLI command in the selector usage guide.

## Next work
- Execute each implementation example in a matching environment and record exact tool/runtime versions, logs, output artifacts and failures.
- Convert proven workflows into reusable agent skill files with clear input/output contracts and fallback behavior.
- Audit individual community skills, dependencies, permissions, licenses and install commands.
- Add hardware benchmarks and agent compatibility tests.
- Review fonts, media, logos, models, HDRIs, textures and other third-party assets individually.
- Build agent-specific adapters and a permission-gated fetch/install layer only after provenance, licensing and execution safeguards are designed.

## Evidence labels
- `verified`: primary source inspected; recorded claims confirmed.
- `partially_verified`: source inspected; some fields unknown.
- `discovered`: candidate source; detailed audit pending.
- `planned`: proposed work, not an existing capability.
- `deprecated`: upstream marks it deprecated or unmaintained.

Do not promote an entry to verified without source revision and audit date.
