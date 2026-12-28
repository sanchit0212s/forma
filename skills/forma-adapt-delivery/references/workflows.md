# Delivery specification

Create a JSON specification containing only required properties. Example:

```json
{"width":1920,"height":1080,"fps":30,"duration":65.6,"duration_tolerance":0.1,"video_codec":"h264","audio_required":true,"audio_codec":"aac","sample_rate":48000,"channels":2}
```

Run `python scripts/check_delivery.py VIDEO --spec SPEC.json --out NEW_REPORT.json --decode` to check properties and a complete FFmpeg decode. It exits nonzero for mismatches and writes the report. Unknown specification keys are rejected so typos cannot silently pass. Technical checks do not certify perceptual quality.

## Captions and localization
Keep source word timing plus editable cue text. Segment by phrases, avoid splitting names/negations, and check minimum readable holds against actual content. For burned captions, use a font with complete script coverage and a renderer with correct shaping; FFmpeg `subtitles` requires libass in that build. Inspect a sample with punctuation, mixed scripts and longest lines before a full export. Caption emphasis and full accessibility subtitles have different density and sound-label needs.

## Aspect variants
Rebuild composition around the important content. A landscape map with tiny labels may need a sequence of close views in portrait; a full desktop tutorial may require overview/detail rather than a crop that removes the next control. Recheck caption-safe space, branding and final call to action in each variant. Preserve evidence and caveats when shortening.

Deliver filenames that identify version/aspect/language. Confirm actual output exists, decodes and matches its specification. Link or preview that artifact rather than merely reporting a render command.

## Observed bilingual failure and correction

A Hindi/English test caused Groq Whisper Large V3 to transliterate the English sentence into Devanagari and misspell a Hindi word. Successful transport and valid timestamps did not make its captions correct. Check each language span against the actual audio and any approved script; keep English in Latin and Hindi in Devanagari unless the user asks otherwise. A declared-language transcription of a bounded span or a focused Gemini audio comparison can help resolve the mismatch, but neither guarantees correctness. Preserve raw ASR, record text corrections, and recheck cue timing after changing segmentation. Do not silently normalize mixed-language output into one script or describe the multilingual path as fully validated from a single sample.
