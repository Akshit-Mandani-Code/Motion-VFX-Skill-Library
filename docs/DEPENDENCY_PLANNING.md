# Dependency and compatibility planning

The repository includes a standard-library prerequisite planner and a one-command preparation workflow.

## One-command preparation

From the repository root:

```bash
python scripts/prepare_video.py --brief "Create a cinematic 3D product launch film with particles, kinetic typography, music and MP4 delivery" --budget free_only --local-only --agent codex --output build/video-plan.json
```

The command:
1. Runs the offline capability selector.
2. Checks a curated set of local prerequisites using read-only probes.
3. Records OS, architecture, Python and logical CPU count (and physical memory where the OS exposes it).
4. Reports missing tools, manual GPU/browser checks, unknown prerequisites and skill-bundle provenance.
5. Writes one combined JSON report for an agent to consume.

Use repeatable `--tag` options when a capability needs to be explicit. Omit `--budget free_only` if paid candidates may be considered. Use `--no-probe` to skip local environment checks. Add repeatable `--bundle PATH` arguments to include acquired review-bundle metadata.

## Standalone dependency report

```bash
python scripts/select_skills.py --brief "Create a 3D motion graphics film" --output build/selection.json
python scripts/plan_dependencies.py --selection build/selection.json --agent codex --output build/prerequisites.json
```

## Probe policy

Only catalog-authored, fixed probes are allowed:
- Executable lookup through PATH, followed by a fixed version argument list.
- Python module discovery using `importlib.util.find_spec`.
- Manual checks for browser GPU features that cannot be reliably established by a generic CLI probe.

The planner does not invoke a shell, interpolate user input into commands, import third-party modules, run skill scripts, inspect environment variables, read API keys, install packages, or contact remote services. A version response only proves that a binary responds; it does not prove codec availability, GPU rendering, runtime compatibility or production readiness.

Install guidance is informational. It is not executed. Package versions, licenses, API/account requirements, costs and hardware constraints must be verified against upstream documentation for the chosen workflow. Missing and unknown prerequisites remain explicit; they are never silently treated as available.

## Acquired skills

When `--bundle` is supplied, the planner reports the acquisition manifest's pinned source commit, declared compatibility/license metadata and review state. The bundle remains untrusted. Inspect all files and dependencies independently; this report does not approve installation or validate bundle hashes. Run the acquisition install command only after the documented license/security review and explicit apply flags.

## Limitations

- The dependency catalog is intentionally curated and finite; unknown skills/tools need manual inspection.
- GPU/VRAM, browser WebGL/WebGPU support, codecs, fonts, plugins, model weights, media assets and external credentials are not automatically validated.
- No dependency resolver can establish legal license compatibility automatically.
- A supported skill directory does not guarantee that an agent host will activate every skill in every context.
