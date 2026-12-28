# Fast production for long or multi-scene videos

Speed comes from working in the right order, reusing what exists and never crashing the machine. The craft bar does not drop. These rules come from timing a real production: most lost time went to polishing before a whole film existed, rendering things twice, and running out of memory.

## Ten rules

1. **Whole film first, polish later.** Script → voice → shots → stills animatic (v0) → one render → assembly (v1) → numbered review rounds. No module gets a second pass until a complete v1 exists. The two polish passes in `forma-premium-finish` then swap improved shots into a working timeline.
2. **Hero-frame gate.** Make one frame per asset class (scene, map, card, quote, title) beside its reference. Lock the look only when it matches, before authoring the rest.
3. **Time-box every module.** One build and one short fix. A shot that misses its box goes into v1 as it is, or a simpler shot replaces it; improve it in review.
4. **Render each shot once.** Check stills or contact sheets first, freeze shared components, then render. Re-render only shots whose inputs changed, by hash or modification time.
5. **Protect memory.** Check free memory before heavy jobs and cap them where the system allows. Run one browser-based render or snapshot job at a time on small machines. Keep FFmpeg graphs to about eight inputs; mix very long soundtracks per chapter.
6. **Parallelise inside one renderer** (worker count), not by starting several. Measure 1, 2 and 3 workers on a real shot; more is often no faster.
7. **Assemble without re-encoding.** Stream-copy hard-cut shots, re-encode only dissolve groups, join with `-c copy`. Bake grain into scenes rather than the final pass. All shots need identical codec settings.
8. **One review per version, on the assembled film.** Pull frames at regular intervals and at each cut, build contact sheets and use a fixed checklist: labels touch their targets, centring, no repeated photo in one frame, text inside its edges, palette, transitions colliding, holds frozen too long, music dropouts.
9. **Keep the critical path moving.** Build audio as soon as voice and shot order are locked; it needs no picture. Start music and research early in the background. Never end on a failed pipeline step.
10. **Keep a state file.** Shots, decisions and a file map in one page, so resumed work reads one file. Report milestones, not every step.

## Budgeting

Measure your own rates on the first shots: seconds of render per second of film for 2D and for 3D, voice generation, and assembly. Multiply by film length before committing to a style; 3D often costs several times 2D, so limit its share when time matters. Work chapter by chapter, authoring the next while the previous renders. Log real clock times and correct the plan on the next film.
