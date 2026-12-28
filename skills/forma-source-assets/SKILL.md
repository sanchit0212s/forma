---
name: forma-source-assets
description: Find, acquire and inspect internet images, videos, demos and other media for an editorial need, including official sources, usable selects, context verification and provenance.
metadata:
  version: "0.2.2"
---

# Source the right material

Before this skill’s work, apply [Forma Guardian](../forma-guardian/SKILL.md) once for the active task. Reuse its requirement/skill/evidence record across specialist calls; check corrections and completion without restarting intake or loading irrelevant skills.

Define the job of the asset: proof, process, orientation, detail, atmosphere or contrast. Identify subject/date/version and meaningful constraints. A bounded request does not need a complete video brief. Read [acquisition](references/acquisition.md), [tool paths](references/tool-paths.md) and, for ambiguous candidates, [worked selections](references/worked-selections.md).

For product/news/explainer work, proactively source official release images, screenshots, diagrams and relevant demo/promotional videos to support the explanation. Do not make the user find direct URLs. Read [official explainer sources](references/official-explainers.md). For stock, archive, music and effects, read [broader sourcing](references/broader-sourcing.md); choose them when they serve the beat rather than as generic filler. Apply the same method to any subject's actual publisher, not just OpenAI.

1. Search the publisher’s distribution channels, not just its documentation: release/product pages, official YouTube videos and livestreams, official social posts, press/media kits and embedded video hosts. Use the relevant mix for the subject; verify account ownership and inspect the actual media. Documentation can verify claims without being the best visual source. See the official-explainer reference for discovery and stopping criteria.
2. Verify identity, context, date/version, usage evidence and fitness. Promotional claims, illustrations and actual demonstrations are different. Official is not automatically cleared for every use.
3. Compare the asset with a webpage or meaningful interaction capture. Select the strongest communication, not the most elaborate file.
4. Acquire through supported source downloads or authorized tools. `scripts/fetch_asset.py` verifies direct public HTTP(S) files; it does not bypass authentication, download arbitrary video-platform URLs or decide rights.
5. Inspect actual content, identify useful ranges/crops and preserve necessary surrounding context. Acquisition, technical verification, content inspection and editorial selection are distinct states.

For a complete edit, check coverage against the actual beat sequence before declaring sourcing finished. Reusing the same asset can establish continuity or a callback, but changing its crop or headline does not make it new coverage. If a small pool repeatedly fills unrelated beats, return to sourcing or capture. Do not impose a universal unique-asset quota; judge whether each recurrence has a concrete editorial job.

Deliver usable assets and a [manifest](references/contracts.md): provenance, usage evidence/unknowns, inspected content, selects and their reasons. Preserve originals and derivative relationships. A blocked source remains a candidate with a blocker. Do not pass generated footage off as a real demo or buy media/upload private sources without applicable authorization. Respect host retrieval/display restrictions. Stop searching when the actual need is met.
