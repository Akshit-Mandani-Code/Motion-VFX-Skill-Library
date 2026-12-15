# Automatic skill selection and execution

## Goal
The user describes the desired result in natural language. The agent infers production requirements, selects the required capabilities and implementation tools from this library, and executes the workflow without requiring the user to know skill names.

## 1. Parse the brief
Extract what is explicit and infer only what is reasonably necessary:

- Deliverable: MP4, social cut, explainer, product film, title sequence, loop, transparent overlay, editable project, etc.
- Story: subject, message, audience, tone, narrative beats and call to action.
- Visual language: references, typography, palette, camera, motion, transitions, VFX, 2D/3D, realism.
- Technical output: duration, aspect ratio, resolution, frame rate, alpha, audio, codecs.
- Inputs: footage, images, logos, fonts, models, voice, music, brand assets.
- Constraints: deadline, budget, local/offline requirement, privacy, OS, available hardware, API keys and permitted licenses.

If an essential production parameter is missing, choose a reversible sensible default and state it. Ask only when ambiguity blocks safe or useful execution.

## 2. Convert requirements into capability tags
Build a requirement matrix for the whole video and individual shots. Typical capability tags include:

- planning: brief-analysis, scriptwriting, storyboarding, shot-planning
- design: art-direction, visual-style, typography, layout, data-visualization
- motion: kinetic-typography, 2d-animation, 3d-animation, procedural-animation, easing, transitions
- effects: compositing, keying, rotoscoping, tracking, particles, simulations, shaders, glow, blur, distortion
- media: footage-ingest, image-processing, audio-editing, captions, color-grading
- delivery: rendering, encoding, upscaling, quality-assurance, format-conversion

Use the actual taxonomy and catalog tags; do not assume the examples above are exhaustive.

## 3. Discover candidates
Search the local repository catalogs first:
- `catalog/skills.json` for agent instruction packs and workflows.
- `catalog/components.json` for reusable visual components and registry assets.
- `catalog/tools.json` for executable engines, libraries and utilities.

Follow each candidate's canonical source. Read its actual skill instructions, installation steps, dependencies and version requirements. Search upstream sources when a capability is missing or a record is stale.

## 4. Apply hard filters before scoring
Reject or mark as unavailable any candidate that:
- cannot deliver the required output or visual capability;
- is incompatible with the active OS, agent, runtime or available hardware;
- violates the user's license, privacy, security, offline or budget constraints;
- requires an unavailable API key, account, paid plan or service;
- has unsafe or untrusted installation/execution behavior;
- conflicts with another selected tool or duplicates a better-supported capability.

Do not silently relax hard constraints. If no candidate passes, explain the gap and offer the nearest valid fallback.

## 5. Rank eligible candidates
Use this default weighted score from 0 to 100. Adjust weights only when the brief clearly prioritizes a different factor.

| Factor | Weight |
|---|---:|
| Capability and visual-quality fit | 30 |
| Runtime/agent/OS/hardware compatibility | 20 |
| Evidence quality, maintenance and provenance | 15 |
| License, privacy and security suitability | 15 |
| Cost and API independence | 10 |
| Integration effort and workflow reliability | 10 |

A high score does not override a failed hard filter. Unknown license, security or cost status must remain visible and may block production use until resolved.

## 6. Build the minimum complete skill set
Select:
- one primary production path/engine where possible;
- only the specialized skills needed for distinct shots or effects;
- shared utilities for ingest, compositing, audio and delivery;
- a QA skill/process;
- one fallback for critical capabilities.

Avoid loading every discovered skill. Prefer fewer well-supported components over a large redundant stack. Use different engines only when they add meaningful value.

## 7. Resolve dependencies and prepare execution
Before installation or execution:
- pin versions or commits where practical;
- verify license and redistribution requirements;
- identify Python/Node/system packages, plugins, codecs, fonts and external assets;
- check hardware and storage needs;
- identify API keys, accounts, network calls and usage charges;
- inspect scripts and commands before running them;
- isolate untrusted code and never print or commit secrets.

Install only selected skills. If the active agent uses a different skill format, adapt the instructions while preserving provenance and license notices.

## 8. Produce and validate
Create a shot plan mapping each shot to selected skills/components/tools. Render a short representative proof first. Validate:
- visual consistency, composition, typography and motion;
- frame rate, dimensions, duration, codec and alpha where required;
- audio sync, loudness and clipping;
- missing media, fonts, plugins and render errors;
- user constraints and asset rights.

Inspect representative frames and the final output. Iterate on defects before delivery.

## 9. Explain the selection
Return a compact selection report:

- brief requirements inferred;
- selected skills/tools and their role;
- per-shot mapping for nontrivial videos;
- rejected alternatives and reason when useful;
- installation/runtime prerequisites;
- known cost, license, API, hardware and compatibility constraints;
- fallback plan;
- QA and render status.

Distinguish selected, installed, executed and verified. These are different states.

## Selection report schema
Use this shape in agent output or machine-readable logs:

```json
{
  "requirements": [],
  "selected": [
    {
      "id": "catalog-record-id",
      "role": "why this is needed",
      "scope": "whole-video or shot identifiers",
      "status": "selected",
      "prerequisites": [],
      "risks": [],
      "fallback_id": null
    }
  ],
  "rejected": [],
  "execution_plan": [],
  "qa": {
    "status": "not_started",
    "checks": []
  }
}
```

This schema is a reporting contract, not proof that the catalog already contains a fully automated selector implementation.

## Machine-readable first-pass selector

Run `python scripts/select_skills.py --brief "<brief>"` before choosing catalog candidates. Use `--budget free_only` or `--local-only` for explicit constraints and repeat `--tag <capability>` when the inferred tags are incomplete. Review its JSON output, especially `coverage.gaps`, `risks`, `alternatives` and the safety flags. See [selector usage](SELECTOR_USAGE.md) and the [selection report schema](../templates/selection_report.schema.json).

The selector is deliberately advisory and offline: it does not fetch upstream sources, install packages, execute code or guarantee runtime compatibility. Continue with the upstream inspection and approval gates below.
