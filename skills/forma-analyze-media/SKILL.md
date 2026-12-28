---
name: forma-analyze-media
description: Inspect footage and sound to understand actions, speech, performance, composition, timing, usable coverage and synchronization before source-dependent editing judgments.
metadata:
  version: "0.2.2"
---

# Analyze media

Before this skill’s work, apply [Forma Guardian](../forma-guardian/SKILL.md) once for the active task. Reuse its requirement/skill/evidence record across specialist calls; check corrections and completion without restarting intake or loading irrelevant skills.

Establish the question and actual media access. A transcript, title or thumbnail cannot establish visual events, delivery or rhythm. Read [inspection method](references/inspection.md) and [tool paths](references/tool-paths.md). The bundled `scripts/media_inspect.py` probes and prepares bounded still/audio samples; it does not understand footage or certify sync. For long-source speech, [cloud setup](references/cloud.md) documents the bounded Groq transcription helper and its JSON, plain-text and WebVTT artifacts. Transcription is speech evidence only; audiovisual understanding requires separate inspection.

1. Inventory sources, stream properties and clocks. State what this host can actually view and hear.
2. Understand the broad progression through temporal inspection where supported, or explicitly labeled partial inspection. Locate consequential actions, statements, reactions and problems.
3. Inspect decision-critical intervals more closely in picture and sound. Relate action timing to speech instead of assuming coincidence. Inspect pauses and causal steps before proposing removal.
4. For camera/screen/audio pairs, establish offset with a common cue, state its sign convention, then check later cues for drift/discontinuity. Matching names or duration prove nothing.
5. Separate observed events, interpretations and proposed interventions. Identify coverage gaps rather than inventing footage.

Inspect visual hierarchy, movement, framing, screen state and readability alongside performance, overlap, ambience and silence. Distinguish intentional aesthetics from defects. Use [contracts](references/contracts.md) for source ranges and coverage reporting.

Return inventory, timecoded findings, candidate ranges with reasons, limits and unresolved questions. Include an inspection line specifying modalities, method, intervals and gaps. Machine transcripts, OCR and remote video analysis are evidence aids; check critical claims. If audio or temporal vision is unavailable, perform supported analysis and label the rest unavailable. Never infer prosody from punctuation or exact cut boundaries from sparse stills. See [worked case](references/worked-case.md).

## Observed bilingual failure and correction

A Hindi/English test caused Groq Whisper Large V3 to transliterate the English sentence into Devanagari and misspell a Hindi word. Successful transport and valid timestamps did not make its captions correct. Check each language span against the actual audio and any approved script; keep English in Latin and Hindi in Devanagari unless the user asks otherwise. A declared-language transcription of a bounded span or a focused Gemini audio comparison can help resolve the mismatch, but neither guarantees correctness. Preserve raw ASR, record text corrections, and recheck cue timing after changing segmentation. Do not silently normalize mixed-language output into one script or describe the multilingual path as fully validated from a single sample.
