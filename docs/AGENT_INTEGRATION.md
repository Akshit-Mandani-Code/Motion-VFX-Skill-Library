# Integrating the library with an AI video agent

This repository is designed to be used as an agent's capability library, not only read as documentation.

## Recommended setup

1. Clone the repository into the agent's workspace.
2. Confirm the agent can read the root `AGENTS.md`.
3. The included `.agents/skills/motion-vfx-video-producer/SKILL.md` is discoverable by Codex, OpenCode and Gemini CLI through their documented `.agents/skills` support. GitHub Copilot also documents `.agents/skills` as a supported project location. Confirm the host's current version, workspace trust and skill permissions.
4. For other agents, use their official project-level skill directory or paste/import the skill folder through their supported mechanism. Do not assume a shared format automatically activates in every host.
5. Keep the repository's scripts and catalogs together; the preparation command expects the repository-relative catalog paths.

## Agent invocation

Give the agent a complete creative brief and ask it to use the repository's `motion-vfx-video-producer` skill. Example:

```text
Use the motion-vfx-video-producer skill from this repository.

Create a 30-second cinematic product launch video in 16:9, 4K delivery, with a restrained premium visual style, 3D product shots, kinetic typography, subtle particles, licensed music, and an H.264 MP4 export. Prefer local/free tools, do not use paid APIs, and ask before installing dependencies or downloading assets.

Analyse the brief, prepare the skill/tool plan, check prerequisites, build a short proof of concept, then produce and QA the complete video. Report actual versions, source revisions, costs, licenses, limitations and render checks. Do not claim unperformed tests.
```

## What the agent can automate

- Capability inference and catalog selection.
- Read-only local checks for curated tools and runtimes.
- A structured JSON plan for downstream orchestration.
- Public GitHub skill acquisition into an untrusted review bundle.
- Installation to the three documented local skill directory layouts after explicit human review.

## What remains agent- and environment-dependent

- Internet research beyond the curated catalog.
- Skill selection quality for ambiguous creative briefs.
- Additional product-specific skill import formats.
- Package installation, credentials, API account setup and paid services.
- GPU/VRAM, browser support, codecs, fonts, plugins and asset rights.
- Actual rendering, visual judgment, audio quality and final delivery.

The agent must not infer that a capability is available simply because it appears in a catalog. Use the prerequisite report, inspect upstream documentation and run a proof of concept.
