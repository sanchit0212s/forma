---
name: forma-composite-shots
description: Integrate video layers through masks, keys, tracking, screen replacement and cleanup, with temporal and perspective checks.
metadata:
  version: "0.2.2"
---

# Composite Shots

Before this skill’s work, apply [Forma Guardian](../forma-guardian/SKILL.md) once for the active task. Reuse its requirement/skill/evidence record across specialist calls; check corrections and completion without restarting intake or loading irrelevant skills.

Define the intended relationship: believable integration, clear picture-in-picture, or deliberately graphic collage. Determine whether crop/transform is enough before selecting keying, roto, tracking or reconstruction. Inspect camera motion, occlusion, lens/perspective, blur, edge detail and lighting across the entire relevant range.

For static screen replacements, map all four corners and retain foreground occlusion. A moving surface requires a supported planar track or manually verified keyframes; a static corner pin is not tracking. An optical-flow method can drift under occlusion or reflections. Check the moment tracking loses evidence and split/re-anchor or change treatment instead of smoothing away the error.

For keys/mattes, inspect edge colors, hair/fine detail, motion blur, spill and foreground color collisions. Adjust matte softness/spill together with the actual background. Ordinary chroma key is a supported classical route; background removal without a key needs a capable available tool, manual masking or another treatment. Do not assume a local neural model can run.

Match scale, perspective, focus, light, grain, motion blur and color when realism is intended. Use premultiplied/straight alpha correctly at import/export; black fringes can be an alpha interpretation error rather than bad source art. Preserve layers and masks. Stabilization may crop/distort or remove useful camera language; preview the tradeoff.

Read [compositing procedures](references/workflows.md) and the selected host tool's documentation. Check a short test and meaningful failure before claiming an adapter supports a shot. Unsupported tracking is a specific capability gap, not permission to claim a static overlay did the same job.

Deliver sources, transforms/masks, editable composition and continuous-range review notes. Inspect occlusions and movement changes in addition to representative stills; a clean frame does not prove a stable shot.
