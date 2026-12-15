# Machine-readable skill selector

The repository includes a standard-library Python CLI that ranks catalog records against a natural-language video brief and writes a JSON plan. It is an advisory selector—not an installer, code runner, web crawler, or guarantee that every returned candidate works in every agent.

## Requirements

- Python 3.9+
- No third-party Python packages
- Run from a clone of this repository

## Quick start

```bash
python scripts/select_skills.py --brief "Create a cinematic 3D product launch film with kinetic typography, particles, music and MP4 delivery"
```

Save a machine-readable plan:

```bash
python scripts/select_skills.py --brief "Create a 3D product promo with particles and color grading" --output build/selection.json
```

Constrain selection:

```bash
python scripts/select_skills.py --brief "Create a motion graphics explainer with animated charts" --budget free_only --local-only
```

Add explicit capability tags when inference needs help:

```bash
python scripts/select_skills.py --brief "A short brand film" --tag kinetic-typography --tag compositing
```

Run tests:

```bash
python -m unittest discover -s tests -v
python scripts/validate_catalog.py
```

## Selection behavior

1. Infer capability tags from phrases in the brief and merge explicit `--tag` values.
2. Match catalog capability/tag metadata. Component names alone are not treated as proof of behavior.
3. Apply hard filters. `--budget free_only` excludes unknown or potentially paid cost records. `--local-only` excludes unknown API/account requirements and known mandatory API/cloud dependencies.
4. Rank candidates using capability coverage, evidence status, known license/cost/API metadata, integration hints and explicitly recorded HyperFrames compatibility.
5. Use a greedy coverage pass to prefer a smaller set that covers more distinct requirements. It does not select multiple records merely because they match the same tag.
6. Return alternatives, uncovered requirements, risk notes and a staged execution checklist.

The score is a ranking aid, not a probability or quality guarantee. It is based on catalog metadata and does not know the active agent, OS, hardware or runtime unless those details are separately checked by the agent. HyperFrames compatibility is not a universal agent-compatibility claim.

## Output

The output follows `templates/selection_report.schema.json` and includes:

- `requirements`: inferred and explicit tags;
- `selected`: a compact candidate set with source, score breakdown, role evidence and risks;
- `alternatives`: other candidates not selected;
- `coverage.gaps`: requirements without a selected catalog match;
- `execution_plan`: review, upstream inspection, proof-of-concept and QA stages;
- `safety`: explicit `auto_install=false`, `auto_execute=false` and `network_access=false`.

## Agent integration

An agent should read `AGENTS.md`, run the selector, then inspect actual upstream skill instructions and component manifests for shortlisted records. Re-check license, cost, API, hardware, dependencies, provenance and active-agent compatibility before installing or executing anything. Ask the user before paid services, destructive changes, or actions that transmit private assets.

## Limitations

- Natural-language inference is rule-based, not an LLM; ambiguous briefs may need explicit tags.
- Many registry component records are name/index-only. Their actual behavior is unknown until manifests are audited.
- The selector does not crawl the internet, fetch upstream skills, install dependencies, run tools or verify render quality.
- Catalogs are finite and not exhaustive; missing capabilities appear in `coverage.gaps`.
- A generic selector cannot make incompatible agent skill formats universally executable; adapters remain future work.
