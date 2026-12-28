# Media access and preparation

Resolve the bundled script relative to this skill, not the current directory. Examples use placeholders; replace them with actual paths and invoke through a structured process call or correctly quoted shell arguments.

```text
python3 <skill>/scripts/media_inspect.py source.mp4 --out inspection-01 --times 0 1.25 2.5
python3 <skill>/scripts/media_inspect.py source.mp4 --out speech-01 --audio-start 10 --audio-duration 15
```

The output directory must be new. `inspection.json` includes content hash, metadata, requested sample times and actual decoded video times. Samples use video PTS normalized to the first decoded frame, not sequence time. Audio extraction uses FFmpeg's input timeline; check stream start offsets before claiming alignment. The script decodes from the start to locate selected video timestamps reliably; do not run dozens of late samples in a multi-hour source when a supported temporal tool is more suitable.

Inspect extracted images through the host's image-viewing tool. At events needing precise temporal judgment, inspect sequential material around the event, not only widely separated stills. The JSON is preparation evidence, not a record of viewing. Manually record inspected intervals and findings separately.

## Temporal perception and cloud speech

Use a supported cloud video/audio analysis API when the task requires temporal understanding unavailable natively. The optional Gemini helper is documented in [cloud setup](cloud.md). It is analysis, not video generation. Record sampling and model uncertainty; a video model is not an exact frame/event detector. Use local sampled images and source clocks to check critical claims.

Speech transcription uses a cloud service, not local Whisper or another local AI model. The provided cloud transcription helper defaults to Groq Whisper Large V3 for quality-sensitive speech and also retains AssemblyAI as an existing alternative. It extracts bounded audio chunks for long sources and emits JSON, normalized text and WebVTT. A provider's transcript does not establish sarcasm, emotion, visible action or mix quality. For performance judgment use actual supported audio analysis/listening and declare limitations.

Extract bounded media with FFmpeg, keep source offsets, and avoid sending entire long recordings when a decisive interval suffices. Credentials stay outside the package. Provider setup, estimated cost and dry-run paths are in [cloud setup](cloud.md).

FFprobe proves stream properties; samples show specific instants; ASR approximates words; cloud analysis offers model-derived observations. No one method grants the evidence supplied by all others.

## Candidate shot boundaries

PySceneDetect can identify abrupt visual changes with classical image processing and no local LLM. Run its installed help, then a bounded `detect-content list-scenes` analysis where useful. Treat boundaries as inspection leads. It cannot judge meaning, identify every dissolve, or decide where a cut should go. Check the user's `.local/bin` if a user-scoped install is not on PATH.
