# Shot integration procedures

## Static inset or green-screen source
Use the chosen editor/composition engine, or FFmpeg filters when they give the needed control. Inspect installed `ffmpeg -h filter=chromakey`, `overlay`, `colorkey` and `perspective` before constructing filters; supported formats and alpha handling differ. Select a representative foreground edge, background color and moving interval. Start with a simple matte, inspect spill/holes, then tune similarity/blend. Keep source and filter specification. Green clothing or fine translucent detail may defeat a simple key; change method or treatment rather than concealing the loss.

## Moving screen replacement
Check whether the chosen tool actually supplies planar tracking. Establish four corners on the visible plane, track through motion, create an occlusion mask for foreground objects, and composite at the correct perspective. Inspect every interval with occlusion, fast motion and reflections. Re-anchor where evidence returns. A hand-keyed transform is acceptable for a short/simple shot if verified; label it accurately.

## Cleanup/stabilization
Define what can be removed without changing evidence. Inspect distortion/crop after stabilization and temporal seams after cleanup. A removed visible error can change the meaning of a tutorial or product test. A clean promotional composition has different evidence requirements from a documentary record.

Practical v0.2 validation uses a controlled chroma-key and overlay fixture. General tracking, difficult roto and professional cleanup remain job-dependent tool workflows; they are not claimed demonstrated by that fixture.
