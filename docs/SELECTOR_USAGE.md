# Machine-readable skill selector

The repository includes a standard-library Python CLI that ranks catalog records against a natural-language video brief and writes a JSON plan. It is an advisory selector—not an installer, code runner, or guarantee that every returned candidate works in every agent.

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

Add explicit capability tags when the natural-language inference needs help:

```bash
python scripts/select_skills.py --brief "A short brand film" --tag kinetic-typography --tag compositing
```

List of current inferred tags is defined in `RULES` in `scripts/select_skills.py`. Extend it as the taxonomy/catalog grows.

## How ranking works

1. Infer capability tags from brief phrases and merge explicit `--tag` values.
2. Match tags against catalog capabilities/tags and cautious name-level matching for registry components.
3. Apply the requested free-only/local-only filters.
4. Score matches using capability coverage, compatibility evidence, audit status, license/cost metadata and integration hints.
5. Return a bounded candidate set per catalog, alternatives, uncovered requirements, risks and a staged execution checklist.

A score is a ranking aid, not a probability or quality guarantee. Catalogs with sparse metadata cannot support precise compatibility claims. Index-only components are explicitly flagged for manifest review. Unknown cost is excluded by `--budget free_only`; unknown API/cloud requirements are excluded by `--local-only`.

## Output

The output follows `templates/selection_report.schema.json` and includes:

- `requirements`: inferred and explicit tags;
- `selected`: ranked skills, tools and components with sources and risk notes;
- `alternatives`: other candidates;
- `coverage.gaps`: requirements without a selected catalog match;
- `execution_plan`: human/agent review and proof-of-concept stages;
- `safety`: `auto_install=false` and `auto_execute=false`.

## Agent integration

An agent should read `AGENTS.md`, run the selector, then inspect the actual upstream skill instructions and component manifests for shortlisted records. It must re-check license, cost, API, hardware, dependencies, provenance and active-agent compatibility before installing or executing anything. Ask the user before paid services, destructive changes, or actions that transmit private assets.

## Current limitations

- Natural-language inference is rule-based, not an LLM; ambiguous briefs may need explicit tags.
- Registry component records often contain only names and source pointers. The selector cannot infer their actual behavior until their manifests are audited.
- It does not crawl the internet, fetch upstream skills, install dependencies, run tools, or verify render quality.
- The catalogs are finite and not exhaustive; missing capabilities appear in `coverage.gaps`.
- A generic selector cannot make incompatible agent skill formats universally executable; adapters remain future work.
