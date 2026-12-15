# Status

Initialized: 2026-12-15.

## Delivered capabilities

### Research catalog
- Inspected official HyperFrames README, skills guide, repository LICENSE and live registry manifest.
- Indexed all 456 registry entries: 210 blocks, 238 components and 8 examples.
- Individually inspected six representative HyperFrames block manifests; the rest remain index-only unless explicitly noted.
- Recorded ten published HyperFrames skill names and install/update behavior.
- Added tool records for Blender, OpenCV, FFmpeg, Three.js, GSAP, WebGL and WebGPU, including known license/cost/integration caveats.
- Added source register, taxonomy, architecture, research methodology and third-party notices.
- Added official Agent Skills interoperability references for Codex, Claude Code, GitHub Copilot, OpenCode and Gemini CLI.

### Automatic selection
- `scripts/select_skills.py` infers capability tags from a brief, applies conservative free-only/local-only filters, ranks catalog records and selects a compact capability-covering set.
- Reports alternatives, evidence, risks and uncovered capability gaps.
- Rule-based and offline; advisory, not an LLM or an exhaustive web crawler.

### One-command preparation and dependency checks
- `scripts/prepare_video.py` combines selection and prerequisite reporting into one JSON output.
- `scripts/plan_dependencies.py` checks a curated set of local prerequisites using fixed read-only executable version checks and Python module discovery.
- Records OS, architecture, Python, CPU count and memory where available; reports missing tools, manual browser/GPU checks and unknown prerequisites.
- `catalog/dependencies.json` defines the probe allowlist and informational install guidance.
- Does not install packages, invoke a shell, read credentials, access the network or execute skill code.

### Skill acquisition and local adapters
- `scripts/acquire_skills.py` fetches public GitHub skill folders, resolves refs to commits, applies bounded/path-safe file selection, validates basic Agent Skills frontmatter, records hashes and creates untrusted review bundles.
- Added a reusable first-party `motion-vfx-video-producer` Agent Skill at `.agents/skills/motion-vfx-video-producer/SKILL.md`.
- Local install adapters are provided for Codex, Claude Code, GitHub Copilot, OpenCode and Gemini CLI project/user skill directories, based on product documentation and recorded in `adapters/agent_adapters.json`.
- Installation verifies file sizes and SHA-256 hashes, rejects unmanifested files and symlink redirection, refuses overwrite, strips executable permission bits and requires explicit license/security review flags plus `--apply`.
- Does not support private GitHub repos, arbitrary hosts, package installation, MCP setup or remote hosted-agent installation.
- Adapter claims are limited to the documented local skill directories; they do not imply that every feature of each host is compatible.

### Examples and CI
- Starter examples exist for Blender, Three.js, FFmpeg, OpenCV and GSAP. Static review only; no successful runtime render/browser execution is claimed.
- GitHub Actions validates catalogs, runs unit tests and compiles Python scripts on pushes and pull requests.

## Evidence and limitations
- HyperFrames: registry index complete; six individual block manifests inspected.
- Blender/OpenCV/FFmpeg/Three.js/GSAP: primary documentation/source reviewed to varying degrees; exact installed binary builds, package versions, codecs, plugins and runtime behavior remain environment-specific.
- WebGL/WebGPU: actual browser/device support requires manual verification.
- Community skill repositories: detailed per-skill security/license/dependency audits remain pending.
- Human review is required for legal licensing, malicious instructions, credentials, external assets and production fitness. This is not a malware scanner or legal opinion.
- The library is not exhaustive and cannot guarantee professional output. Agents must run a proof of concept and inspect the final render.

## Validation history
- GitHub Actions run #55 (commit `282e02d`, 2026-12-15) passed catalog/probe validation, all 27 unit tests, Python compilation and the one-command preparation smoke test.
- Run #46 also passed the complete preparation workflow and first-party skill metadata validation; #55 validates the subsequent telemetry, dependency-catalog and documentation changes.

## Practical completion boundary
The reusable repository toolkit is implemented: catalog → automatic selection → read-only prerequisite report → quarantined skill acquisition → reviewed local installation → production/QA instructions.

Future catalog expansion, per-community-skill audits, additional agent adapters, real rendering benchmarks and GPU/browser matrices are ongoing maintenance/research—not missing core workflow stages.
