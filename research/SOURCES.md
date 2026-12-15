# Source register

Status distinguishes a link discovered from a source whose primary content has been inspected.

| Source | Type | Audit target | Status | Findings |
|---|---|---|---|---|
| https://github.com/heygen-com/hyperframes | Official | Core, skills, docs, packages, registry | partially_verified | Root README, LICENSE, skills guide, registry manifest inspected; Apache-2.0; registry currently indexes 456 entries (210 blocks, 238 components, 8 examples). |
| https://github.com/heygen-com/hyperframes/blob/main/docs/guides/skills.mdx | Official docs | Skill inventory, install/update behavior | partially_verified | Ten published skill names and install/update commands inspected; optional Pro/hosted features noted. |
| https://github.com/heygen-com/hyperframes/blob/main/registry/registry.json | Official registry | Registry index and item types | partially_verified | Full manifest inspected; 456 names/types indexed in catalog/components.json. Six block manifests individually inspected. |
| https://github.com/heygen-com/hyperframes/tree/main/skills | Official | Skill files and references | partially_verified | Core skill and registry skill directory structure inspected; full per-skill dependency audit remains. |
| https://github.com/charlie947/motion-graphics-skills | Community | Skill files, scripts, license | discovered | Individual audit pending. |
| https://github.com/Jakeschincariol/video-production-skills | Community | Production workflows, dependencies | discovered | Individual audit pending. |
| https://github.com/saranambiar/hyperframes-video-agent-skills | Community | Agent workflows and QA | discovered | Individual audit pending. |
| https://github.com/mozgii/mozgii-library-skills-hyperframes | Community | Inventory, provenance, licenses | discovered | Individual audit pending. |
| https://github.com/VisualxIntelligence/motion-tools-and-skills | Community | Tools, skills, integrations | discovered | Individual audit pending. |
| https://github.com/iart-ai/motion-skills | Community | Skills and installable packs | discovered | Individual audit pending. |
| https://github.com/blixvip/skills | Community | Motion pipelines and scripting | discovered | Individual audit pending. |
| https://github.com/imMamdouhaboammar/motion-graphics-skills | Community | HyperFrames workflows | discovered | Individual audit pending. |
| https://github.com/securityvisions/motion-graphics-skill | Community | Local production workflow | discovered | Individual audit pending. |
| https://gsap.com/docs/v3/ | Official docs | Timeline, plugins, licensing | discovered | Detailed audit pending. |
| https://threejs.org/docs/ | Official docs | 3D rendering and compatibility | discovered | Detailed audit pending. |
| https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API | Platform docs | Browser GPU API | discovered | Detailed audit pending. |
| https://developer.mozilla.org/en-US/docs/Web/API/WebGPU_API | Platform docs | Browser GPU API/support | discovered | Detailed audit pending. |
| https://docs.blender.org/ | Official docs | 3D and rendering integration | discovered | Detailed audit pending. |
| https://ffmpeg.org/documentation.html | Official docs | Media processing and filters | discovered | Detailed audit pending. |

## HyperFrames registry audit notes

- Registry manifest: `registry/registry.json`.
- Current index: 456 items: 210 `hyperframes:block`, 238 `hyperframes:component`, 8 `hyperframes:example`.
- Every indexed name/type is recorded in `catalog/components.json`.
- Six representative block manifests were individually inspected: `data-chart`, `transitions-3d`, `transitions-dissolve`, `vfx-liquid-glass`, `vfx-shatter`, and `camera-dolly-zoom`.
- Remaining individual item manifests, implementation files, runtime dependencies, external assets and per-asset licenses have not been audited.
- The upstream repository LICENSE is Apache-2.0. This does not establish rights to every embedded font, image, video, logo, sound or third-party dependency.

Add findings to individual records with source revision and audit date. A source link alone is not an audit.
