# Preparation and clocks

Run `python scripts/prepare.py SOURCE --out NEW_DIR --start 2 --duration 8 --width 960 --fps 30` for a new SDR H.264/AAC derivative. Omitting duration uses the remaining source. Width is a maximum; the helper does not upscale. For metadata-free material, inspect whether it is SDR and add `--assume-sdr` only when justified. It records source hash, input start time, requested range, original streams and measured output. Source inputs are never modified. Use full-quality originals for conform; fractional requested starts are quantized by the output frame grid and the record states this tolerance.

The helper maps the first video and optionally one audio stream. It does not preserve every track or create a high-bit-depth mastering intermediate. Inspect rotation and display aspect after normalization. Sources with unknown/custom log profiles require profile-aware preparation outside this helper. `--audio-stream` selects an audio ordinal rather than guessing a language track.

## Sync procedure
1. Identify two separated common events, such as clap/click plus visible contact. Record camera time and external-track time for each.
2. Fit external_time = offset + rate × camera_time. An offset alone is valid only if rate is effectively 1 over the program length.
3. Apply the inverse mapping to place the external source on camera time. Preserve the original media and mapping; account for any retiming already applied.
4. Check a third event between anchors and an end event after correction. Report residual error in frames or milliseconds. Similar-looking waveforms alone are not sufficient for a confident match.

VFR source timestamps are authoritative; a CFR proxy approximates them on a frame grid. Do not assign frame N from a nominal rate to source time without checking actual timestamps. For multichannel audio, choose the correct microphone tracks before mixing; stereo downmix is not a substitute for channel identification.
