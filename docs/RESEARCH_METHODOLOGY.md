# Research methodology

## Source priority
1. Official project documentation and source.
2. Official package registry and release metadata.
3. Maintainer-authored examples and tests.
4. Community repositories with inspectable source and license.
5. Tutorials/demos as supporting evidence only.

## Audit every entry
- Repository identity, canonical URL, exact skill path.
- Commit SHA or release/tag.
- Author/maintainer and license.
- Agent format, installation, runtime and OS.
- Language, package and system dependencies.
- External APIs, credentials, accounts, telemetry.
- Price, subscription, quotas, trial terms, offline availability.
- CPU, RAM, GPU, VRAM, storage, network where documented.
- Capabilities demonstrated by source/examples.
- Limitations, maintenance signals, issues, security concerns.
- HyperFrames integration path and tested compatibility.
- Reproducible test, output, and QA result.

## Cost labels
- `free_open_source`: open-source license; no mandatory paid service identified.
- `free_local`: free local software; inspect model/assets separately.
- `freemium`: free tier plus paid features/quotas.
- `trial`: time-limited trial.
- `paid`: paid license/subscription.
- `usage_based`: metered API/cloud charges.
- `unknown`: not established.

Never conflate a free skill with a free service it calls.

## Security
Treat community content as untrusted. Inspect shell commands, install hooks, downloads, network access, environment-variable handling, credentials, and destructive operations before execution.
