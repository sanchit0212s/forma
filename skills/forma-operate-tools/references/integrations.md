# Open tool selection and practical integrations

Choose from the task outward. Available tools enlarge the choices; they do not form a compulsory chain. This is an extensible set, not a whitelist. Add a new integration when it materially improves quality, reliability or cost, after checking its actual documentation, provenance and licensing. Prefer original project repositories over repackaged scripts. Do not install tools just to fill a catalog.

## Available paths

| Need | Useful options | What they do not prove |
| --- | --- | --- |
| Trim, extract, resize, reframe, mux, transcode, audio measurement | FFmpeg/FFprobe; existing native editor when appropriate | Editorial understanding or a good mix |
| Authored motion/composition | Remotion; HyperFrames; other suitable existing tool | One universal visual style or mandatory engine |
| Speech timestamps | Groq cloud transcription; AssemblyAI cloud alternative | Delivery, intent or perfect word accuracy |
| Temporal audiovisual understanding | Gemini API when configured; native multimodal tools when supported | Frame-exhaustive perception or infallible interpretation |
| Direct media acquisition | Forma fetch helper; source-provided downloads | Correct version, relevance or usage rights |
| Supported web/platform media | yt-dlp | Every site supported forever, rights or permission to bypass access controls |
| Candidate shot boundaries | PySceneDetect | Semantic scene structure, meaningful pauses or recommended cut points |
| UI capture | Existing browser/screenshot/recording tool; Playwright if an authorized workflow supports it | A screenshot being a continuous recording or a recreation being authentic evidence |
| 3D animation and product staging | Three.js/react-three-fiber, optional @remotion/three, Blender or another suitable 3D tool | Accurate product geometry from a single image |
| Textures, HDRIs, models | Original asset sources such as Poly Haven with verified per-asset context | Accurate geometry of a particular branded or religious object |

Check the machine before heavy work: free memory, cores and disk. By default run speech, vision and other neural inference in the cloud rather than loading large local models; use local models only when the machine clearly has room and the user wants them. Lightweight classical media processing remains useful. Run heavy browser/render tasks sequentially, use appropriate proxies, and lower preview resolution or concurrency when memory is tight. Hardware is a constraint to work around, not a reason to force all jobs into one engine.

Do not assume a paid generative-video subscription. Code-authored animation, video, diagrams, mockups and spatial scenes are fully in scope. Paid services, including generative video, remain possible when the user already has or approves them and the job needs them.

## Installed open-source tools

If commands are not on PATH after a user-scoped `uv tool install`, check the user's `.local/bin` before reinstalling. Do not assume any particular absolute home path.

```text
uv tool install --python python3 yt-dlp
uv tool install --python python3 scenedetect
yt-dlp --no-playlist --skip-download --dump-single-json <authorized-source-page>
scenedetect -i <source-video> -o <new-output-directory> detect-content list-scenes
```

Consult installed help: these projects change. Prefer discovery first; actual download uses a specific source and output path, original metadata and no overwrite. Preserve the publisher page and usage evidence in the asset manifest. Avoid printing full info JSON with signed media URLs into chat. No browser-cookie extraction or login bypass is enabled by Forma.

PySceneDetect marks visual changes. Inspect candidate boundaries; camera motion, flashes and fades can confuse detectors. Lower-resolution classical analysis can reduce resource use. Do not turn detected shot boundaries into automatic edits.

## 3D and physical products

“Vox style” means visual-journalism explanation, not voxel geometry. Choose spatial geometry only when the actual brief benefits; define silhouette, camera, material, lighting and motion and keep complexity appropriate to the machine. A native 3D route may be better than either composition engine. No Blender install is required just to use this package; choose it when a job benefits.

Use real garment/product photos, models or measured geometry where fidelity matters. A flat T-shirt mockup cannot prove drape or fit; a sculpture's silhouette or iconography cannot be invented as an accurate product view. Ice-cream texture/melt shots need appropriate footage or explicitly illustrative treatment. A software demonstration needs real action/state evidence when making capability claims. The skills should identify which material is missing and acquire or request it specifically.

## Costs and credentials

Ask the user for their budget before the first paid call and record it. Do not silently subscribe, and treat a maximum as a limit rather than a target. Prefer existing entitlements, free classical tools and pay-as-you-go calls. Estimate meaningful jobs, inspect usage and reserve headroom for revisions. Provider budget alerts are not necessarily hard caps; local per-call estimates do not enforce an account-wide monthly limit. Count all providers together before committing new spending.

Cloud helpers read environment variables or a local private credential file outside this package. No key is included in archives, logs or chat. A provider connector, direct API, CLI or native tool is acceptable: choose the best-supported path instead of insisting on one mechanism. See the analysis skill's cloud setup for API specifics.

## Original sources

- [yt-dlp](https://github.com/yt-dlp/yt-dlp): upstream downloader, source under Unlicense; distributed binaries can include other licenses.
- [PySceneDetect](https://github.com/Breakthrough/PySceneDetect): classical scene detection, BSD-3-Clause; dependencies have their own licenses.
- [Remotion Three integration](https://www.remotion.dev/docs/three): use when 3D within a Remotion composition is helpful.
- [Three.js](https://github.com/mrdoob/three.js): general 3D framework; install only for a relevant task.
- [Poly Haven asset license](https://polyhaven.com/license): asset licensing, separate from website/API usage terms.

These are integration choices and documentation, not a claim that every possible operation has been live-tested.

## Packaged operations

Continuous silent browser recording is implemented by this skill’s capture helper. Media preparation, delivery checks, narration, project inventory and preference persistence live in their owning skills. Read each helper’s help rather than creating another pipeline. Broader tracking, 3D and color workflows use an appropriate available tool and require a job-specific check.
