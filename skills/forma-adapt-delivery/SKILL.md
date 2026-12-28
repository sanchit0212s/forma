---
name: forma-adapt-delivery
description: Recompose videos for destinations and aspect ratios, produce captions or localization, and verify exported files against explicit delivery requirements.
metadata:
  version: "0.2.2"
---

# Adapt Delivery

Before this skill’s work, apply [Forma Guardian](../forma-guardian/SKILL.md) once for the active task. Reuse its requirement/skill/evidence record across specialist calls; check corrections and completion without restarting intake or loading irrelevant skills.

Read the actual destination and brief; verify current platform requirements only when needed. Define dimensions/aspect, duration, frame rate, codec/container, audio, captions and color expectations. Keep platform-dependent values out of permanent defaults.

Recompose for the destination rather than center-cropping blindly. Protect faces, gestures, controls and evidence. A readable desktop demonstration may require a different shot order or split detail/overview in portrait. Short versions need their own setup and payoff; retain caveats that materially change a claim. Preserve original long-form work.

Use word timings as a starting point for captions, then segment by meaning and comfortable reading. Check names, punctuation, speaker changes and timing against the audio. Distinguish dialogue subtitles, accessibility sound labels and emphasis graphics. Use a font with required glyphs; Hindi shaping and mixed Latin/Devanagari line breaks need visual inspection. Translation requires a separate meaning/pronunciation review; transcription is not translation.

Keep editable caption sources and export requested sidecar/burned-in versions. Avoid covering relevant interface controls or chart labels. Text expansion in another language can require retiming or layout changes. A dub must be timed after synthesis, not fitted by guessing words per minute.

Run [check_delivery.py](scripts/check_delivery.py) against an explicit specification to probe properties and optionally decode the entire output. It checks file mechanics, not story, color appearance or listening quality. Use `forma-review-cut` for audiovisual judgment and recheck changed scenes plus affected boundaries.

Deliver the actual media, editable project, captions and concise verified properties/limitations. Publishing is a separate action. Read [delivery recipes](references/workflows.md) for variants, captions and specification examples.
