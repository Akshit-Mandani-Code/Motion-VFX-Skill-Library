# Agent skill selection policy

The full automatic workflow is defined in [AGENT_AUTOPILOT.md](AGENT_AUTOPILOT.md). This file is the concise selection checklist.

Given any video brief, the agent must:

1. Extract deliverable, story, audience, style, shots, media inputs, technical output and constraints.
2. Convert the requirements into capability tags using the project taxonomy.
3. Search `catalog/skills.json`, `catalog/components.json` and `catalog/tools.json`, then inspect canonical upstream skill instructions.
4. Apply hard filters for capability, compatibility, license, security, cost, privacy, API/account and hardware constraints.
5. Rank eligible candidates using the weighted policy in `AGENT_AUTOPILOT.md`.
6. Select the minimum complete set: primary engine, specialized shot/effect skills, shared pipeline utilities, QA and critical fallbacks.
7. Resolve and pin dependencies; install only selected skills and inspect scripts before execution.
8. Create a shot-to-skill execution plan; render a short proof-of-concept before full production.
9. Inspect representative frames, audio and technical output; revise and rerender if QA fails.
10. Report what was selected, installed, executed and verified as distinct states.

Never select a skill based only on its title or README claims. Never treat a catalog entry as proof that a skill is installed or executable. Never treat `discovered` or `partially_verified` entries as fully verified.

Do not silently relax user constraints. If no candidate passes, report the gap and propose the closest compliant fallback.
