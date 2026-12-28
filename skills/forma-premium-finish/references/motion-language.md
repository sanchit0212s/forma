# Motion language (defaults to adapt per project; write the chosen set into motion-language.md)

Numbers assume 30 fps; scale proportionally. Deviate on purpose, then keep the deviation consistent.

**Easings (name them, reuse them)**
- `enter`: fast start, soft landing (cubic-bezier .16,1,.3,1 / GSAP power3.out or expo.out).
- `exit`: slow start, quick finish (power2.in), shorter than the entrance.
- `move`: reposition (power3.inOut). `pop`: back.out(1.4–1.7) for emphasis only, max one pop per beat.
- `settle`: tiny overshoot then rest for objects with weight. Linear only for tickers, progress bars, loops.

**Durations**: micro (icon/tick) 0.15–0.25 s; text/line entrance 0.45–0.7 s; panel/card 0.6–0.9 s; scene transition 0.5–0.9 s; camera push on stills 4–8 s at 3–8% scale; exits 60–70% of entrance.

**Stagger**: 0.04–0.09 s between items in a group, ordered by reading/importance; never everything at once, never more than ~0.6 s total stagger.

**Text**: reveal by line or word with masked slide-up (overflow hidden) + opacity; emphasise key words with colour/weight/underline draw; kinetic type timed to speech onset (±2 frames); holds long enough to read.

**Camera and depth**: slow push/drift on every still; parallax between 2–3 layers (different speeds ~0.6/1/1.4×); subtle depth blur on background; light sweeps/glows tied to accents; fine film grain (3–6%) unifies graphics and footage.

**Data/diagrams**: draw lines/strokes in, count numbers up with easing (tabular figures), highlight the one comparison that matters, dim the rest, label directly instead of legends.

**Transitions (choose 2–3 types per video)**: motivated wipe along a shape in the scene; match-cut on shared shape/position; whip/blur push on energetic beats; scale-through into the next element; simple cut on speech edits. Always carry one persistent anchor (logo, bar, line, number) across scenes.

**Rhythm**: vary scene length (rule of 3 short–1 long); put one accent every 1.5–3 s to refresh attention; resolve into stillness before key statements; land key moves on beats/speech stress.

**Sound pairing**: soft whoosh on travel, tick/click on UI, low hit on big reveal, riser 1–2 s before a payoff; levels 12–20 dB under speech; no sound on every motion. Whooshes are optional: some viewers dislike them, so honour a stored preference and use ticks, hits or silence instead.

**Engine notes**: HyperFrames — single paused seekable GSAP timeline, no free-running timers; Remotion — frame-derived interpolate/spring only. Previews at half resolution first.
