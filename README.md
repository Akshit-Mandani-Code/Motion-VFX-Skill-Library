# Motion & VFX Skill Library

A source-audited capability library and preparation toolkit for AI agents producing professional video: motion graphics, VFX, 2D/3D animation, compositing, audio-reactive design and rendering.

**Principle: discover broadly, verify deeply, integrate selectively.** A skill is not verified merely because it appears in a README or registry.

## Quick start

Clone this repository, use Python 3.9+ (standard library only), then run:

```bash
python scripts/prepare_video.py --brief "Create a cinematic 3D product launch film with particles, kinetic typography, music and MP4 delivery" --budget free_only --local-only --agent codex --output build/video-plan.json
```

This creates a combined selection and prerequisite report. It does not install packages, fetch external skills or execute downloaded code.

To select without probing the local environment:

```bash
python scripts/prepare_video.py --brief "Create a motion graphics explainer with animated charts" --no-probe
```

For explicit capability hints, repeat `--tag <capability>`. Use `--budget free_only` only when paid or unknown-cost options must be excluded. See [dependency planning](docs/DEPENDENCY_PLANNING.md).

## Start here

**Verified local Agent Skills targets:** Codex, Claude Code, GitHub Copilot, OpenCode and Gemini CLI. Dedicated Cursor, hosted ChatGPT Skills and MCP transport are not implemented. See [adapter matrix](adapters/agent_adapters.json) and [integration guide](docs/AGENT_INTEGRATION.md).

- [Project scope](docs/PROJECT_SCOPE.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Automatic agent skill selection](docs/AGENT_AUTOPILOT.md)
- [One-command preparation and dependency planning](docs/DEPENDENCY_PLANNING.md)
- [AI agent integration guide](docs/AGENT_INTEGRATION.md)
- [Reusable video producer Agent Skill](.agents/skills/motion-vfx-video-producer/SKILL.md)
- [Machine-readable selector CLI](docs/SELECTOR_USAGE.md)
- [Skill acquisition and agent adapters](docs/ACQUISITION_AND_ADAPTERS.md)
- [Agent entry instructions](AGENTS.md)
- [Research methodology](docs/RESEARCH_METHODOLOGY.md)
- [Capability taxonomy](docs/TAXONOMY.md)
- [Source register](research/SOURCES.md)
- [Skill catalog](catalog/skills.json)
- [Component catalog](catalog/components.json)
- [Tool catalog](catalog/tools.json)
- [Prerequisite probe catalog](catalog/dependencies.json)
- [Combined preparation report schema](templates/video_preparation_report.schema.json)
- [Agent adapter matrix](adapters/agent_adapters.json)
- [Runnable implementation examples](examples/README.md)
- [Current status](STATUS.md)
- [Contributing](CONTRIBUTING.md)

## Coverage

Official HyperFrames skills/docs/registry; community skill collections; motion graphics and typography; VFX and compositing; transitions; 2D/3D and procedural animation; shaders; audio-reactive graphics; editing, rendering and QA.

Every catalog entry records source/provenance, license, cost, API/hardware requirements, compatibility and evidence status where known. Unknown values stay unknown. Third-party code is not copied unless its license permits redistribution.

The catalog is a research foundation, not a claim of exhaustive verification. Six HyperFrames block manifests were individually inspected; the remaining indexed registry entries are not all audited. Community repositories marked `discovered` are leads, not vetted recommendations. See [third-party notices](THIRD_PARTY_NOTICES.md) and [current status](STATUS.md).

## Local validation

```bash
python scripts/validate_catalog.py
python -m unittest discover -s tests -v
python -m py_compile scripts/*.py
```

Python scripts use the standard library. Browser examples may require network access for pinned CDN modules; their runtime rendering is not claimed as tested.
