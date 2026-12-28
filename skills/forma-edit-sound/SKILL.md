---
name: forma-edit-sound
description: Create narration and edit dialogue, music, ambience, silence and sound effects into an intelligible, intentional video mix.
metadata:
  version: "0.2.2"
---

# Edit Sound

Premium Finish applies: sound design must drive and confirm on-screen motion (accents, risers, ducking, room tone, ~-14 LUFS / <=-1 dBTP for web). See [Premium Finish](../forma-premium-finish/SKILL.md).

Before this skill’s work, apply [Forma Guardian](../forma-guardian/SKILL.md) once for the active task. Reuse its requirement/skill/evidence record across specialist calls; check corrections and completion without restarting intake or loading irrelevant skills.

Establish sound roles from the treatment: voice carrying meaning, environment locating a scene, music shaping progression and effects clarifying action or expression. Listen through supported audio access before diagnosing subjective defects. A transcript cannot establish sarcasm; a waveform cannot establish natural denoising.

Use [narrate_groq.py](scripts/narrate_groq.py) (recommended, English and Saudi Arabic) or [narrate.py](scripts/narrate.py) (Gemini: more languages, longer takes, or when Groq's daily voice limit is reached). Both use the configured private key, save their requests and results, and never retry automatically. Dry-run first to estimate cost; it is an estimate, not a provider hard cap. Use actual voice duration to set the edit, then verify wording, names, pronunciation, omitted/repeated phrases and beginning/end. Other suitable existing TTS tools remain possible. Narration is not automatic permission to write or change a script.

For dialogue, select takes and preserve meaningful breaths/pauses. Remove defects with local edits before global processing. Use matched room tone and short crossfades for cut continuity; aggressive denoise/gates can create metallic artifacts and pumping. Compare processed and original at matched loudness. Existing multitrack speech must retain channel/offset meaning.

Choose music by arc, instrumentation, edit points and dialogue masking, not just genre tags. Keep track/version and usage provenance. Shape levels around phrases; fast sidechain ducking can breathe unnaturally. Use tactile effects selectively for product work and silence when it supports anticipation or comedy.

Read [sound processing](references/workflows.md) for dialogue, narration, musical edits and loudness. Measure integrated loudness/true peak and channel compatibility; a delivery target depends on the actual destination. Use a measured two-pass normalization when needed, then remeasure the encoded file. Do not normalize each dialogue sentence independently.

For Hindi or mixed-language work, preserve names, code-switching and script; review language-specific pronunciation and subtitle segmentation. Do not claim native-listener approval from a successful API response.

Return mix/stems where requested, narration inputs, timing, source licenses, measured output and listening coverage. Mark unassessed sound quality explicitly.
