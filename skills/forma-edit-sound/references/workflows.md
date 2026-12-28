# Audio operations

## Narration

Choose the provider by the job. A key existing does not mean its free allowance covers the script.

| | Groq `narrate_groq.py` | Gemini `narrate.py` |
| --- | --- | --- |
| Best for | Short English reads; also Saudi Arabic | Longer reads, other languages, styled delivery |
| Input | Up to 12,000 characters, sent as parts of 200 or fewer and joined | Up to 4,000 characters in one request |
| Free plan, checked 2026-12-28 | 10 requests/min, 100/day, 1,200 tokens/min, 3,600 tokens/day | Free tier in supported countries; content may be used to improve Google's products |

Limits and terms change: check [Groq limits](https://console.groq.com/docs/rate-limits), [Gemini pricing](https://ai.google.dev/gemini-api/docs/pricing) and [Gemini regions](https://ai.google.dev/gemini-api/docs/available-regions). Do not send private or client scripts through Gemini's free tier without the user's agreement.

### Groq

Run `python scripts/narrate_groq.py script.txt --out NEW_DIR --dry-run`, then without `--dry-run`. The first use needs the model terms accepted once by the account owner in the Groq console; the script prints the link. Never accept them on the user's behalf. Parts are kept, so `--resume` sends only what is missing after a limit or error. `part_starts` in `result.json` gives the join points: listen there for a change of tone, and move a sentence break if one is audible. Optional `--direction warm` style words make the read more acted; none is the most natural. See [Orpheus on Groq](https://console.groq.com/docs/text-to-speech/orpheus).

### Gemini
Run `python scripts/narrate.py script.txt --out NEW_DIR --dry-run` to see the exact model and estimate without credentials or network. Then rerun without dry-run for an authorized generation. The helper uses Gemini 3.8 Flash TTS, configurable voice/style, bounded input, private environment/config credentials and a single request. It saves a failure checkpoint and never retries automatically after an unknown outcome. Budget estimate assumes a slow reading rate plus headroom; it cannot impose a provider-side output cap. Check actual usage/duration and replan before more takes.

Official schema: [Gemini speech generation](https://ai.google.dev/gemini-api/docs/speech-generation). Recheck [pricing](https://ai.google.dev/gemini-api/docs/pricing) if using the helper after its dated rates expire. Returned WAV is inspected, not blindly renamed PCM. Multi-speaker and voice cloning are outside this helper; use a separately verified path when actually requested.

## Mix and measure
Use `ffmpeg -i INPUT -af loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json -f null -` as an example measurement with chosen targets, not a universal platform standard. For correction, feed measured I/TP/LRA/threshold and target_offset into the documented second pass, with `linear=true` where valid; inspect whether the filter falls back to dynamic normalization. Set output sample rate explicitly and remeasure the encoded output. Loudness alone cannot detect an unnatural voice or poor music choice.

For music under dialogue, set a conservative bed and automate phrase-level changes; optionally use tested sidechain compression, checking release/pumping. Avoid hard ducking on every syllable. Check mono compatibility and the quietest/loudest speech sections. Silence/ambience can be a deliberate treatment, not an error to fill.

## Multilingual
Retain language/code-switching in transcription. Use a pronunciation list for names and technical terms, then verify the generated take; spelling changes for pronunciation belong in TTS input records, not silently in factual captions. For Hindi, check Devanagari shaping and meaningful line segmentation; do not substitute transliteration unless requested.

## Observed bilingual failure and correction

A Hindi/English test caused Groq Whisper Large V3 to transliterate the English sentence into Devanagari and misspell a Hindi word. Successful transport and valid timestamps did not make its captions correct. Check each language span against the actual audio and any approved script; keep English in Latin and Hindi in Devanagari unless the user asks otherwise. A declared-language transcription of a bounded span or a focused Gemini audio comparison can help resolve the mismatch, but neither guarantees correctness. Preserve raw ASR, record text corrections, and recheck cue timing after changing segmentation. Do not silently normalize mixed-language output into one script or describe the multilingual path as fully validated from a single sample.
