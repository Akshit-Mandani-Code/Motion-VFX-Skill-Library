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

## Implementation examples
- Added starter examples for Blender, Three.js, FFmpeg, OpenCV and GSAP under `examples/`.
- Static source review only; no matching runtime execution has been recorded.

## Automatic selector
- Added `scripts/select_skills.py`, a standard-library CLI that infers capability tags, applies conservative free-only/local-only filters, ranks records and uses greedy coverage selection.
- Added selection JSON schema, usage guide, sample briefs and unit tests.
- Selector is advisory/offline and never fetches, installs or executes external code.

## Acquisition and agent adapters
- Added `scripts/acquire_skills.py` with public GitHub source resolution, commit pinning, bounded file acquisition, path/symlink/submodule rejection, Agent Skills frontmatter validation, SHA-256 manifests and untrusted quarantine bundles.
- Added local installer adapters for Codex, Claude Code and GitHub Copilot project/user skill directories, based on the VS Code Agent Skills reference.
- Installer verifies bundle hashes, rejects unmanifested files, refuses overwrite, strips executable bits and never runs downloaded scripts.
- Installation requires explicit license/security review attestations and `--apply`; unknown license evidence is blocked.
- Added acquisition tests, adapter matrix, documentation and GitHub Actions validation workflow.
- Security review remains a human/operator responsibility. This is not a malware scanner, legal license determination, dependency installer or remote hosted-agent integration.

## Validation status
- GitHub commits and file writes succeeded.
- GitHub Actions workflow was added to run catalog validation, unit tests and Python compilation on pushes/PRs.
- Runtime/CI results are pending; do not describe tests as passed until a workflow run reports success.

## Next work
- Confirm GitHub Actions passes and fix any failures.
- Add adapters only after verifying each product's official discovery behavior.
- Add signed provenance and optional pinned-commit updates.
- Add safe dependency reporting and reviewable SBOM output.
- Audit individual community skills, their dependencies, permissions, licenses and install commands.
- Execute implementation examples in matching environments and record versions, logs, outputs and failures.
- Review fonts, media, logos, models, HDRIs, textures and third-party assets individually.

## Evidence labels
- `verified`: primary source inspected; recorded claims confirmed.
- `partially_verified`: source inspected; some fields unknown.
- `discovered`: candidate source; detailed audit pending.
- `planned`: proposed work, not an existing capability.
- `deprecated`: upstream marks it deprecated or unmaintained.

Do not promote an entry to verified without source revision and audit date.
