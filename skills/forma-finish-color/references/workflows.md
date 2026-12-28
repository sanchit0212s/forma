# Color procedure

1. Probe original streams and record source profile evidence. Confirm full/limited range and HDR/log interpretation with camera/source information when tags are missing or unreliable.
2. Choose working/output color spaces for the destination and supported tool. Apply a real conversion where required, then normalize exposure/white balance and match shots before adding a look.
3. Compare adjacent frames and meaningful anchors; use scopes if available. Preserve product detail, skin and chart readability. Inspect highlights and gradients after compression.
4. Export with consistent transfer/primaries/matrix/range metadata and inspect decoded output. Correct tags do not repair incorrectly transformed pixels.

For known SDR Rec.709, use the existing editor's color controls or appropriate classical filters for limited corrections. Keep before/after frames and transformation parameters. Do not apply SDR proxy operations to PQ/HLG just because FFmpeg can encode the file.

For mixed HDR/SDR, use the chosen tool's documented color-management/tone-map workflow. FFmpeg support depends on installed filters/build; inspect `zscale`/`tonemap` support and current documentation before use. Preserve originals and compare a short highlight-rich test. A browser display without calibrated HDR capability cannot certify a professional HDR finish.

Validation of metadata and controlled SDR transforms supports mechanical correctness only. General shot matching and high-end color judgment need the actual images and suitable viewing conditions.
