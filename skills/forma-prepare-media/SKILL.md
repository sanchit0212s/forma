---
name: forma-prepare-media
description: Prepare footage and audio for reliable editing with probes, proxies, bounded excerpts and reversible transforms while preserving source clocks and originals.
metadata:
  version: "0.2.2"
---

# Prepare Media

Before this skill’s work, apply [Forma Guardian](../forma-guardian/SKILL.md) once for the active task. Reuse its requirement/skill/evidence record across specialist calls; check corrections and completion without restarting intake or loading irrelevant skills.

Inspect streams before converting: dimensions, rotation, sample aspect, frame rates, start times, audio tracks/channels and color metadata. Name the source clock; container time, first decoded video frame and first audio sample may differ. Never reset each stream independently when their offset carries synchronization.

Use the existing analysis helper for source inventory and deliberate samples. Use [prepare.py](scripts/prepare.py) for a bounded editing proxy or accurately re-encoded excerpt with a source mapping record; run `--help` first. It preserves relative A/V timing through the container timeline and rejects HDR/log-like input unless the operation is supported. Its ordinary H.264 proxy is for SDR viewing/editing, not archival mastering. Keep originals available for final conform.

Choose normalization only for an actual problem. A constant-frame-rate proxy can stabilize a VFR editing workflow; it may duplicate/drop frames and cannot be described as lossless. Preserve the input clock mapping for retranscription, cut ranges and replacement with originals. Do not resample audio or flatten channels unnecessarily. Select language/commentary tracks explicitly for multitrack material.

For separately recorded camera/screen/audio, identify shared sync events near both beginning and end. Constant offset and drift are different: apply an offset for the first, estimate a slope from separated anchors for the second, then check an intermediate anchor. Drift corrections also affect picture timing. Ambiguous matches need another anchor, not guessed alignment. Speech timestamps alone cannot establish lip sync.

Output an inventory, derivative paths, exact operation and source-to-derivative clock, measured properties and remaining issues. Keep unknown interpretation fields unknown; ask for camera/profile information only when it changes processing. Do not overwrite or relabel originals.

Read [preparation and synchronization](references/workflows.md) for proxy, VFR, rotation and drift procedures.
