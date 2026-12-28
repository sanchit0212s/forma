---
name: forma-premium-finish
description: Set and enforce the premium craft bar for every Forma video — a unified design system, motion language, layered graphics, coherent sound and frame-level polish passes — so output reads as a $10k professional edit, not a competent assembly. Use for any task that makes or revises graphics, motion, titles, captions, composites or a final cut.
metadata:
  version: "0.3.0"
---

# Premium Finish

The target is the finish of a professionally art-directed, ~$10,000 edit. This is a standing requirement for all Forma video work. It sets craft quality only; it does not choose the story, tone or subject — those come from the brief and `forma-direct`.

Read [Forma Guardian](../forma-guardian/SKILL.md) once. Then use this skill alongside the specialists: it governs *how well* they execute.

## Why AI-made edits fall short (fix these first)

- Graphics are authored element by element with no shared system, so type, colour, easing, spacing and effects drift between scenes.
- Motion is treated as optional ("a label can simply appear"). Appear-and-cut reads as a slideshow.
- The engines' craft guides exist but go unread. Reading them is required here.
- Review looks at a few stills or a transcript, so rhythm, hierarchy and polish defects are never seen.
- A render that completes is treated as done. Nothing forces a second and third polish pass.

## Required workflow (do not skip steps; record each in the Guardian record)

1. **Design system before any scene.** Write `design-system.md` in the project: palette (bg, surface, text, one primary accent, one secondary, semantic colours) as hex tokens; two typefaces max (one display, one text/mono) with a size scale for 1080p; spacing/safe-area grid; corner radius, stroke, shadow/glow and grain rules; icon/illustration style; logo/lockup rules; caption style. Derive it from the brief, brand and subject — not a stock template. Read `hyperframes-creative/references/{house-style,video-composition,typography,visual-styles,design-spec}.md` and a fitting `palettes/*.md` or `frame-presets/`. Respect any brand/project spec as normative. Avoid the banned-font list unless a brand requires it.
2. **Motion language before animating.** Write `motion-language.md` from [motion language](references/motion-language.md): a small set of named easings, durations, stagger, entrance/exit/hold patterns and transition types reused everywhere. Read `hyperframes-creative/references/motion-principles.md` and the relevant `hyperframes-animation` rules, blueprints and transitions (principles transfer to Remotion; keep that engine's own timing rules).
3. **Style frames first.** Render 3–5 key stills (opening, densest info state, data/diagram, lower-third/caption, closing) at final resolution and look at them. Fix hierarchy, contrast, alignment and emptiness before building motion. Do not proceed on a style frame you would not show a client.
4. **Layered scenes.** Every graphic scene has background treatment, midground content and foreground detail (see video-composition.md); real depth (parallax, scale, blur/light falloff), not flat cards on flat fills. Every still image or screenshot gets deliberate camera motion or treatment (push, parallax, crop reframing, masks), never a static pasted rectangle.
5. **Connected motion.** Elements enter and exit with purpose and *relate*: shared elements morph or carry across cuts (match cuts, persistent anchors, wipes motivated by content). No random transition per scene. One transition vocabulary per video.
6. **Sound and picture as one.** Sound design drives and confirms motion (whooshes/ticks/impacts on key moves at the right level, risers into reveals, ducked music under speech, room tone, silence for emphasis). Use `forma-edit-sound`. Visual accents land on beats and speech emphasis.
7. **Build, render, inspect, polish — minimum two full polish passes.** After each render run [qa.py](scripts/qa.py) and actually view the contact sheet, plus full-resolution frames at: every scene entrance, mid-animation, hold and exit; the densest frame; caption frames. Score with the [rubric](references/rubric.md). Fix everything scoring below 4/5 and re-render. Stop only when every dimension is ≥4 and no automatic-fail item applies.
8. **Coherence audit.** Compare first, middle and last scenes side by side: same type system, colour discipline, motion language, grade, sound texture. Inconsistency is a defect.
9. **Honest delivery.** Report rubric scores, what was viewed (frames/ranges) and what could not be judged (e.g. motion feel without playback). Never claim "$10k quality" — show evidence and name remaining weaknesses.

## Hard rules

- Never ship default-looking work: stock gradients, centred white-on-dark text blocks with fade-in, emoji icons, clip-art, hard cuts between unrelated graphic scenes, unanimated screenshots, mismatched fonts, text on busy footage without protection, inconsistent caption styling.
- Every number, label and chart is source-correct (`forma-research-context`); beauty never overrides accuracy.
- Keep speech intelligible and dominant; keep safe margins (title-safe ~90%, platform UI zones for vertical).
- Preserve authentic demos and recorded performance; premium finish frames them, it does not replace them.
- Respect storage rules: source only what the edit needs; no bulk downloads or persisted asset libraries.
- Everything stays editable: tokens and timings live in parameters/files.
- Render sequentially and use proxies/low-res previews first (check free memory); render the final at full quality only after the passes.

## Hand-offs

Treatment → `forma-direct`; assets → `forma-source-assets` / `forma-create-visuals`; motion → `forma-design-motion` (must follow this skill); picture/sound → `forma-edit-picture`, `forma-edit-sound`; grade → `forma-finish-color`; review → `forma-review-cut` (must apply the rubric); delivery → `forma-adapt-delivery`.
