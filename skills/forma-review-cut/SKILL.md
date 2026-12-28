---
name: forma-review-cut
description: Inspect a specific video version for editorial effectiveness, factual integrity, audiovisual defects and actionable timecoded revisions with explicit review coverage.
metadata:
  version: "0.2.2"
---

# Review Cut

Before this skill’s work, apply [Forma Guardian](../forma-guardian/SKILL.md) once for the active task. Reuse its requirement/skill/evidence record across specialist calls; check corrections and completion without restarting intake or loading irrelevant skills.

Apply the [Premium rubric](../forma-premium-finish/references/rubric.md): run `forma-premium-finish/scripts/qa.py` (use `/opt/homebrew/bin/python3`), view the contact sheet and full-size frames at scene entrances, mid-motion, holds, exits and the densest frames, score all ten dimensions with timecodes, and report automatic fails first. Identify the exact output, brief and chosen treatment before review. Separate full playback with sound, sampled frames, model-sampled audiovisual analysis and metadata checks. Record ranges and modality actually inspected. If continuous watching/listening is unavailable, review what is accessible and name the remaining coverage; do not claim human-level playback.

First assess whether the viewer can follow the argument/action, where attention goes, what emotional/performance beat survives, and whether the result meets the treatment. Then inspect technical defects: sync, clipped or missing audio, flash frames, freezes, unavailable media, matte drift, broken glyphs and unreadable evidence. A dark shot, still frame or silence may be intentional. Automated detections identify candidates, not defects.

Check claims against sources and transformations. An intact transcript can accompany a misleading reaction cut; accelerated UI can imply false speed; a chart can be numerically correct but use a misleading scale. Compare the actual relevant input/output states. Preserve uncertainty rather than making the story appear more conclusive.

Use three finding classes: objective defect, brief violation, and optional aesthetic alternative. Prioritize viewer impact and confidence. Each actionable finding needs output time/range, observed evidence, consequence and a specific repair. Do not prescribe extra motion or shorter shots merely because a different style would use them — but a rubric score below 4 is a defect to repair, not an aesthetic alternative.

Review corrections in the new rendered version, including changed-region entry/exit and linked audio/captions. Do not mark proposed fixes as verified. Avoid endless polish loops: stop when consequential issues are resolved and remaining differences are preferences or stated limits.

Read [review method and challenge cases](references/workflows.md). Deliver a concise timecoded report, version identity, coverage and pass/fail/open status by actual requirement. Pair `forma-adapt-delivery` mechanical checks with editorial inspection; neither substitutes for the other.

Apply [the opening test](../forma/references/openings.md): the first 1–2 seconds must make a stranger care.
