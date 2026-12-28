# Remotion and HyperFrames: choose by the work

Both engines are available to Forma; neither is a mandatory processing path. Direct media operations, native editing, capture, 3D and other supported tools remain equally valid choices. Their capabilities overlap; these are selection heuristics, not speed benchmarks or mutually exclusive territories.

| Situation | Starting choice | Check before committing |
| --- | --- | --- |
| Existing working Remotion/React composition | Remotion | Required change fits existing architecture and dependencies |
| Existing HTML/CSS/GSAP composition | HyperFrames | Media timing, layout and requested motion remain supported |
| Reusable React components, data-driven variants, explicit frame calculations | Remotion | Component reuse actually helps; version/API compatibility |
| HTML layout or interface material, DOM/CSS design with GSAP choreography | HyperFrames | Deterministic timeline and readable layout, including audio handling |
| Fresh composition with no strong implementation preference | Either after comparing actual requirements | Media, effects, editability, preview/debugging and revision effort |
| A particular effect or media requirement is uncertain | Small focused check in the promising engine | Verify the disputed operation; don't build the entire job twice |

Choose a suitable existing engine unless switching earns its cost. Neither engine is intrinsically more cinematic, better for every documentary, or guaranteed faster. An expressive effect can be supported by both. Quality depends on treatment and implementation.

## Decide whether an engine is needed at all

For a trim, reframe, extraction, format conversion or media assembly, compare FFmpeg, an existing editor and a composition framework against actual quality, revision, speed, setup and cost needs. Choose FFmpeg only when it has a relevant advantage, not merely because the task looks small. Use a browser capture route for actual UI behavior. Use a suitable 3D authoring/rendering tool for geometry and camera work. Do not rebuild footage in a composition framework without a benefit. For overlays or animations, either engine may help; choose based on requirements.

## Invoke existing skills

Find skills by names/descriptions in the current catalog, not hardcoded cache paths.

- Remotion: `remotion-best-practices` (often plugin-prefixed `remotion:`) routes creation, markup, multimedia, Studio and rendering. Load `remotion-create` only for a new composition/project; `remotion-markup` for authored code; `remotion-studio` for previews; `remotion-render` for an explicitly requested export.
- HyperFrames: `hyperframes` supplies HTML composition rules; `hyperframes-cli` supplies init/lint/validate/inspect/preview/render; `gsap` adds motion implementation guidance when needed. A website capture task can use its website-to-hyperframes skill if that is actually the requested workflow.

Check tool versions and a project's package/lockfile. Do not silently upgrade a working project. Use the installed CLI help when commands differ from references. Verify a relevant composition/preview, not just a version number.

## Intent and implementation

The user's requested editorial range outranks generic aesthetic defaults from tool skills. Do not impose a stock palette or template; derive the design system from the brief. But never skip designed entrances, a consistent transition vocabulary and layered composition: `forma-premium-finish` is mandatory regardless of engine. Create a project-specific design brief from the chosen treatment when needed. Keep actual runtime constraints: valid structure, deterministic time, proper media/audio behavior, loading and frame boundaries. Aesthetic freedom is not permission to ignore those mechanics.

For HyperFrames, confirm its current video/audio separation and timeline registration rules. For Remotion, preserve frame-based timing and read current markup guidance. Avoid generic JavaScript timers and nondeterminism in either engine.

Use both in one work only if an actual advantage outweighs moving media, matching clocks/color/audio and retaining editable source. No conversion layer is provided. If one engine is unavailable, explain the concrete gap and consider the other; never claim dual-engine readiness from installation alone.

## Reference sources

- [Remotion fundamentals](https://www.remotion.dev/docs/the-fundamentals): React compositions and frame metadata.
- [HyperFrames introduction](https://hyperframes.app/docs/1-startup/1-introduction): HTML composition and deterministic video rendering.

Consult current official documentation for API-sensitive work. These sources establish the underlying models, not universal comparative performance.

## No artificial tool hierarchy

Do not rank tools as basic/advanced, cheap/premium or small-task/large-task by identity. Assess relevant factors for the actual operation: output quality and fidelity, correctness, useful control, preview/inspection, revision effort, existing project reuse, setup/processing time, marginal cost and memory. State the decisive reason briefly when the choice matters. Not every choice needs a benchmark or full scoring table.

Examples: a small crop inside an existing Remotion composition can be quickest and most reviewable there; extracting many source clips with FFmpeg may be faster and avoid duplicating project work; an already-authored HyperFrames sequence may preserve animation/revision control better than a shell transform. These are conditional benefits, not rules assigning work by status. A small task does not automatically go to a lower-level tool, and a visually important task does not automatically go to a composition framework. If two options are effectively equal, choose the one that fits the current work with less switching; do not invent a quality or cost advantage.
