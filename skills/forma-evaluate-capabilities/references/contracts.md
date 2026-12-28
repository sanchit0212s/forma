# Shared handoff contracts

Use these field meanings when work crosses skills. Do not require every record for every task. Omit irrelevant fields; mark unknowns rather than manufacturing completeness. Paths should be relative to a project/package when possible. Secrets are never part of a handoff.

## Media identity and time

- `asset_id`: stable project identifier, distinct from the filename and URL.
- `path`, `source_url`, `media_type`, `duration`, `dimensions`, `frame_rate`, `time_base`, `audio_streams`: record observed values; unknown when not probed.
- Time ranges identify the asset and clock: source time, reference-video time, or sequence time. Use seconds or frame counts with an explicit rate; do not silently mix them. Source and sequence time diverge after retiming.
- `sync`: paired asset IDs, alignment method, measured offset, confidence, drift check and unresolved sections. A single clap establishes an offset, not proof of stable alignment throughout.
- `inspection`: what was actually watched, listened to, sampled, transcribed or machine-detected; tool and coverage when material.

## Evidence ledger

Each observation carries `asset_id`, time range, modality inspected, observed action/speech/sound/composition, editorial relevance and uncertainty. Separate `observation` from `interpretation` and `proposal`. Machine transcripts and detector results remain candidates until checked where the decision depends on them. Document uninspected intervals.

## Editorial brief and treatment

Record purpose, audience, desired experience, deliverables, fixed requirements, source constraints and any unanswered questions that could materially change treatment. A decision records the proposed choice, evidence or intent it serves, a plausible alternative when useful, and what would cause reconsideration. Style commitments describe concrete behavior across picture, graphics and sound.

## Asset manifest

For each external candidate record identity, original landing page, publisher, media URL when available, discovery date, asset type, relevant statement/beat, useful source range, provenance confidence, usage terms/license evidence, attribution requirements and acquisition state. Distinguish `candidate`, `acquired`, `inspected`, `selected`, and `excluded`.

An acquired asset additionally records local relative path, source filename, actual media properties and checksum when tooling supports it. Keep original and derivative paths separate; retain the crop/trim/retime relationship. A download response or filename alone does not prove a usable asset. Usage state can be `documented`, `unclear`, or `restricted`; it is not a legal opinion. Preserve the relevant terms URL and evidence rather than relying on the publisher's reputation.

## Edit and revision state

A beat or edit decision references source assets and ranges, purpose, speech/screen action relationship, visual treatment, sound relationship and sequence placement if decided. Distinguish planned work from implemented work. Link generated or reconstructed material to its origin and required disclosure.

Review findings identify output version, sequence time, observable problem, viewer impact, priority, suggested intervention and recheck state. Separate defects, brief violations and subjective alternatives. Never mark a proposed fix as verified.

## Capability evidence

Record the capability, test request/fixture, host/tool configuration, what was exercised, actual result, evidence location and limitation. `instruction-draft`, `tooling-available`, `isolated-check-passed`, and `production-observed` are different states. Passing one scenario does not confer general mastery.
