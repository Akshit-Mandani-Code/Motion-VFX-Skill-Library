# Source register

Status distinguishes a link discovered from a source whose primary content has been inspected.

| Source | Type | Audit target | Status | Findings |
|---|---|---|---|---|
| https://github.com/heygen-com/hyperframes | Official | Core, skills, docs, packages, registry | partially_verified | Root README, LICENSE, skills guide, registry manifest inspected; Apache-2.0; registry indexes 456 entries. |
| https://github.com/heygen-com/hyperframes/blob/main/docs/guides/skills.mdx | Official docs | Skill inventory, install/update behavior | partially_verified | Ten published skill names and install/update commands inspected. |
| https://github.com/heygen-com/hyperframes/blob/main/registry/registry.json | Official registry | Registry index and item types | partially_verified | 456 names/types indexed; six representative block manifests inspected. |
| https://github.com/heygen-com/hyperframes/tree/main/skills | Official | Skill files and references | partially_verified | Core and registry skill directory structure inspected; full per-skill dependency audit remains. |
| https://docs.blender.org/api/current/ | Official docs | Python automation, data, GPU, scene and render APIs | partially_verified | Current Python API documents bpy and GPU modules; Blender supports broad 3D production pipeline. |
| https://projects.blender.org/blender/blender | Official source | License and application capabilities | partially_verified | Project repository states GPL-3.0; individual files can have compatible differing licenses. |
| https://github.com/opencv/opencv | Official source | Image/video processing and license | partially_verified | Current repository states Apache-2.0; audit 3rd-party modules and codec dependencies separately. |
| https://ffmpeg.org/legal.html | Official legal docs | LGPL/GPL build and redistribution obligations | partially_verified | LGPL-2.1+ default; optional GPL parts can change resulting license; inspect exact build configuration. |
| https://ffmpeg.org/documentation.html | Official docs | Filters, codecs, media pipeline | discovered | Detailed filter/codec audit pending. |
| https://github.com/mrdoob/three.js | Official source | WebGL/WebGPU renderer, API, license | partially_verified | Current repository describes WebGL and WebGPU renderers and identifies MIT license. |
| https://github.com/mrdoob/three.js/blob/dev/LICENSE | Official license | Redistribution | partially_verified | MIT license inspected. |
| https://threejs.org/docs/ | Official docs | Scene graph, animation, materials, loaders, shaders | discovered | Detailed API audit pending. |
| https://gsap.com/docs/v3/ | Official docs | Timeline, plugins, licensing | discovered | License/plugin terms require dedicated audit. |
| https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API | Platform docs | Browser GPU API | discovered | Detailed support and limitations audit pending. |
| https://developer.mozilla.org/en-US/docs/Web/API/WebGPU_API | Platform docs | Browser GPU API/support | discovered | Detailed compatibility audit pending; don't assume universal support. |
| https://github.com/charlie947/motion-graphics-skills | Community | Skill files, scripts, license | discovered | Individual audit pending. |
| https://github.com/Jakeschincariol/video-production-skills | Community | Production workflows, dependencies | discovered | Individual audit pending. |
| https://github.com/saranambiar/hyperframes-video-agent-skills | Community | Agent workflows and QA | discovered | Individual audit pending. |
| https://github.com/mozgii/mozgii-library-skills-hyperframes | Community | Inventory, provenance, licenses | discovered | Individual audit pending. |
| https://github.com/VisualxIntelligence/motion-tools-and-skills | Community | Tools, skills, integrations | discovered | Individual audit pending. |
| https://github.com/iart-ai/motion-skills | Community | Skills and installable packs | discovered | Individual audit pending. |
| https://github.com/blixvip/skills | Community | Motion pipelines and scripting | discovered | Individual audit pending. |
| https://github.com/imMamdouhaboammar/motion-graphics-skills | Community | HyperFrames workflows | discovered | Individual audit pending. |
| https://github.com/securityvisions/motion-graphics-skill | Community | Local production workflow | discovered | Individual audit pending. |

## HyperFrames registry audit notes

- Registry manifest: `registry/registry.json`.
- Current index: 456 items: 210 blocks, 238 components, 8 examples.
- Every indexed name/type is recorded in `catalog/components.json`.
- Six representative block manifests were individually inspected: `data-chart`, `transitions-3d`, `transitions-dissolve`, `vfx-liquid-glass`, `vfx-shatter`, and `camera-dolly-zoom`.
- Remaining individual item manifests, implementation files, runtime dependencies, external assets and per-asset licenses have not been audited.

## Ecosystem integration findings

- Blender: Python API provides scene/data access and automation; GPU module exposes shader, buffer, texture and GPU-state APIs. Treat Blender as a separate 3D/render worker, not a browser runtime dependency.
- OpenCV: useful for frame analysis, tracking, optical flow, segmentation and image transforms; connect through Python/C++ workers and exchange frames with the media pipeline.
- FFmpeg: strong ingest, filter, transcode and output backbone. Capture exact build configuration and codec/library notices; LGPL/GPL status is build-dependent.
- Three.js: browser 3D engine with WebGL and WebGPU renderers; suitable for procedural 3D scenes and shader-driven motion.
- GSAP: timeline/orchestration layer for DOM/SVG/canvas/3D properties; verify current licensing and plugin terms before shipping.
- WebGL/WebGPU: low-level browser GPU APIs, not turnkey animation libraries. Add browser/device capability checks and fallback rendering.

The repository license of a tool does not license user media, fonts, models, HDRIs, textures, sound effects, stock video or other third-party assets.


## Implementation example references

| Example | Primary documentation | Status |
|---|---|---|
| Blender background scripting | https://docs.blender.org/manual/en/dev/advanced/command_line/arguments.html | inspected; example added; runtime not run |
| Three.js WebGL renderer | https://threejs.org/docs/pages/WebGLRenderer | inspected; example added; browser runtime not run |
| FFmpeg filters | https://ffmpeg.org/ffmpeg-filters.html | inspected; example added; runtime not run |
| OpenCV VideoCapture / VideoWriter | https://docs.opencv.org/4.x/d8/dfe/classcv_1_1VideoCapture.html and https://docs.opencv.org/4.x/dd/d9e/classcv_1_1VideoWriter.html | source links recorded; detailed API audit and runtime test pending |
| GSAP timeline and license | https://gsap.com/docs/v3/ and https://gsap.com/standard-license | timeline example added; Standard No Charge License inspected; competitive visual no-code builder restriction recorded |

The example CDN versions are pinned in the HTML import maps/module URLs. Network access is needed when loading the browser examples unless dependencies are vendored locally. The scripts do not bundle third-party assets.


## Agent Skills interoperability references

| Source | Type | Audit target | Status | Findings |
|---|---|---|---|---|
| https://code.visualstudio.com/docs/agents/reference/agent-skills-reference | Official VS Code docs | Codex, Claude Code and Copilot skill directories and SKILL.md format | inspected | Documents project and personal paths for the three VS Code harnesses. |
| https://opencode.ai/docs/skills/ | Official OpenCode docs | Skill discovery, precedence and permission behavior | inspected | Documents `.agents/skills` as a supported source and skill permission controls. |
| https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/using-agent-skills.md | Official Gemini CLI docs | Workspace/user discovery and skill activation | inspected | Documents `.agents/skills` as workspace/user alias and explicit in-session activation/consent. |
| https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills | Official GitHub docs | Copilot skill locations and import | inspected | Documents project skill directories and personal locations; exact behavior depends on Copilot surface. |

The adapter matrix records local file-placement support only. It does not imply identical skill activation, permission prompts, tool availability or hosted-product support across all agent surfaces.
