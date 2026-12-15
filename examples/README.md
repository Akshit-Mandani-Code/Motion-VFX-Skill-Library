# Runnable implementation examples

These examples are small integration probes, not production presets. They demonstrate one reliable entry point per engine and are designed to be extended into agent skills.

| Engine | Example | Runtime prerequisites | Status |
|---|---|---|---|
| Blender | [Procedural animated scene](blender/procedural_scene.py) | Blender with bundled Python | Static review only; runtime not run here |
| Three.js | [Particle scene](threejs/index.html) | Modern browser; internet for pinned CDN modules | Static review only; browser runtime not run |
| FFmpeg | [Video filter pipeline](ffmpeg/process_video.sh) | FFmpeg build with required filters/codecs | Static review only; runtime not run |
| OpenCV | [Edge-preview video](opencv/edge_preview.py) | Python, opencv-python, input video, usable MP4 writer | Static review only; runtime not run |
| GSAP | [Timeline scene](gsap/index.html) | Modern browser; internet for pinned CDN module | Static review only; browser runtime not run |

## Safety and reproducibility
- Use media and assets that you own or are licensed to process.
- Check the exact binary build, codec, plugin and asset licenses before redistribution.
- Pin dependencies and record the tested version before production use.
- Run scripts only on trusted inputs; never enable automatic execution of untrusted project files.
- A successful syntax/catalog check is not evidence of a successful render or browser run.
