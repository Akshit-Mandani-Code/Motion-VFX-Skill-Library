# Motion & VFX Skill Library

A source-audited capability library for AI agents producing professional video: motion graphics, VFX, 2D/3D animation, compositing, audio-reactive design, and rendering.

**Principle: discover broadly, verify deeply, integrate selectively.** A skill is not verified merely because it appears in a README or registry.

## Start here
- [Project scope](docs/PROJECT_SCOPE.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Automatic agent skill selection](docs/AGENT_AUTOPILOT.md)
- [Machine-readable selector CLI](docs/SELECTOR_USAGE.md)
- [Skill acquisition and agent adapters](docs/ACQUISITION_AND_ADAPTERS.md) — fetch, review and install portable skills.
- [Agent entry instructions](AGENTS.md)
- [Research methodology](docs/RESEARCH_METHODOLOGY.md)
- [Capability taxonomy](docs/TAXONOMY.md)
- [Source register](research/SOURCES.md)
- [Skill catalog](catalog/skills.json)
- [Component catalog](catalog/components.json)
- [Tool catalog](catalog/tools.json)
- [Agent adapter matrix](adapters/agent_adapters.json)
- [Runnable implementation examples](examples/README.md)
- [Current status](STATUS.md)
- [Contributing](CONTRIBUTING.md)

## Coverage
Official HyperFrames skills/docs/registry; community skills; motion graphics and typography; VFX and compositing; transitions; 2D/3D and procedural animation; shaders; audio-reactive graphics; editing, rendering, and QA.

Every catalog entry records its upstream source/revision, license, dependencies, cost, hardware/API requirements, compatibility, and audit status. Unknown values stay unknown. Third-party code is not copied unless its license permits redistribution.

The initial catalog is a research foundation, not a claim of exhaustive verification. See [third-party notices](THIRD_PARTY_NOTICES.md).

## Ecosystem catalogs
- [Tool and engine catalog](catalog/tools.json) — Blender, OpenCV, FFmpeg, Three.js, GSAP, WebGL and WebGPU.
- [HyperFrames registry catalog](catalog/components.json) — indexed official registry entries and audit status.
- [Skill catalog](catalog/skills.json) — official and community skill sources.
- [Source register](research/SOURCES.md) — inspected sources and remaining research.

## Local validation
```bash
python scripts/validate_catalog.py
python -m unittest discover -s tests -v
python -m py_compile scripts/*.py
```
