# Architecture

## Layers
1. Discovery sources — official docs, repositories, registries, package indexes.
2. Provenance — canonical URL, commit/tag, author, license, audit dates.
3. Normalized catalog — skills, components, tools, engines, assets, workflows.
4. Taxonomy — searchable capabilities and relationships.
5. Compatibility graph — agent format, runtime, OS, renderer, dependency versions.
6. Policy checks — licensing, security, privacy, cost, external-service requirements.
7. Agent selection — minimum suitable capability set for a brief.
8. Execution adapters — HyperFrames, browser runtimes, desktop/DCC tools, FFmpeg.
9. Verification — render tests, frame snapshots, audio checks, media inspection.

## Entity types
- Skill: agent-facing instructions/workflow.
- Component: reusable visual building block.
- Tool: executable CLI, library, service, or application.
- Engine: runtime or rendering environment.
- Asset: font, model, footage, texture, sound, or template.
- Workflow: ordered process using multiple entities.
- Benchmark: repeatable test with expected result.

## Selection flow
Brief → requirements → capability tags → catalog search → license/security/cost checks → dependency resolution → implementation → render → visual/technical QA → report.

Do not assume a skill written for one agent (Codex, Claude Code, etc.) is portable without adaptation. Record its format and runtime requirements.
