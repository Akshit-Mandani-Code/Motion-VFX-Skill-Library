# Skill acquisition and agent adapters

This layer fetches portable Agent Skills from public GitHub repositories, stores them as untrusted review bundles, verifies their contents, and installs reviewed bundles into supported agent discovery directories.

## Supported source

- Public GitHub repositories only (https://github.com/{owner}/{repo}).
- Repository, tree/<ref>/<skill-folder> and blob/<ref>/<path> URLs.
- Supply --skill-path when a repository contains multiple skills.
- Supply --ref for a branch/tag/commit that cannot be represented unambiguously in the URL.
- GitHub API rate limits apply. Private repositories, submodules, symlinks, hidden files, oversized bundles and truncated recursive trees are rejected.

## Stage 1 — Fetch into quarantine

    python scripts/acquire_skills.py fetch --source https://github.com/OWNER/REPOSITORY/tree/main/path/to/skill --dest .skill-review/my-skill

The command downloads only a constrained set of files (SKILL.md, scripts/, references/, assets/, and license/notice files). It validates basic Agent Skills frontmatter, checks path safety, records the upstream commit and SHA-256 hashes, and creates manifest.json.

The result is untrusted. No downloaded code is executed. Inspect SKILL.md, all scripts, dependencies, references, assets and license terms. A license file's presence is not proof that the skill or all bundled assets may be redistributed.

## Stage 2 — Review

Before installation, a human/operator must independently establish:
- the upstream source and commit are the intended ones;
- the license covers the skill files and intended use/redistribution;
- scripts and instructions are safe and do not request secrets, disable safeguards, exfiltrate data or run destructive commands; identify telemetry/account-linked usage events and obtain consent before any are sent;
- dependencies, API keys, network calls, hardware and costs are understood;
- asset/font/media rights are separately understood.

Unknown licensing is blocked. A frontmatter license identifier or repository LICENSE file is evidence to inspect, not legal approval.

## Stage 3 — Install to an agent

The installer supports five documented local directory mappings. The three VS Code harness mappings are documented in the VS Code Agent Skills reference; OpenCode and Gemini CLI independently document the shared `.agents/skills` alias:

| Target | Project scope | User scope |
|---|---|---|
| OpenAI Codex | .agents/skills/<name>/ | ~/.agents/skills/<name>/ |
| Claude Code | .claude/skills/<name>/ | ~/.claude/skills/<name>/ |
| GitHub Copilot | .github/skills/<name>/ | ~/.copilot/skills/<name>/ |
| OpenCode | .agents/skills/<name>/ | ~/.agents/skills/<name>/ |
| Gemini CLI | .agents/skills/<name>/ | ~/.agents/skills/<name>/ |

Install is an explicit filesystem operation. It requires both review attestations and --apply:

    python scripts/acquire_skills.py install --bundle .skill-review/my-skill --agent codex --scope project --workspace . --license-reviewed --security-reviewed --apply

For user scope, use --scope user. Existing skill folders are never overwritten. The installer verifies recorded file sizes and SHA-256 hashes, rejects unmanifested files and symlinks, refuses symlinked adapter parent directories, copies only the skill payload and strips executable permission bits. It does not run scripts.

## Interchange format and adapters

SKILL.md plus optional scripts/, references/ and assets/ is the portable interchange package. Agent-specific discovery paths are adapter configuration, not changes to the skill contents. The adapters cover five documented local target layouts. A shared format alone does not guarantee compatibility with every agent surface or runtime.

## Limits

- GitHub public repositories only; no GitLab, Bitbucket, arbitrary URL downloads or private repository authentication.
- No recursive dependency installer, package-manager invocation, MCP server setup or tool configuration.
- No automatic license/legal determination or malware guarantee.
- The installer is a local CLI. It does not install into a remote agent account or hosted chat product.
- The initial YAML frontmatter parser intentionally accepts a conservative simple subset; complex YAML should be normalized/reviewed rather than guessed.
- Skills are instructions and may reference external tools. Installation does not make those tools available or prove compatibility with the active model/agent.
