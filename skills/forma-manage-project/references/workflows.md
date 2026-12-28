# Portable project state

A minimal project.md contains: purpose/audience, treatment and user overrides, source manifest, editable entrypoint, active output, dependency versions, render command, outstanding findings and next authorized action. A small project can use a few paragraphs.

Keep original source media and a manifest with source URL, hash, source clock and permitted usage context. Derivatives record parent asset and transforms. A timeline or code project needs its actual source and dependency lockfile; a final MP4 alone is not editable handoff.

Run `python scripts/project_state.py snapshot PROJECT --files project.md assets.json render/package.json render/src/Root.tsx --out state.json`. Paths must stay inside PROJECT and resolve to regular non-symlink files. Include actual media and font files when portability requires them. The helper refuses overwrite and verifies exact listed hashes with `verify PROJECT --manifest state.json`. It does not claim unlisted files are covered.

For transfer, copy the project to another path, verify the snapshot, then check dependencies and perform a representative rebuild. If sources are intentionally external, list their retrieval/location separately. Never distribute private keys, browser profiles or caches.

Before updating installed skills, verify the current receipt and preserve any modifications. Use the previous release's installer to remove only unchanged owned files, then install the new verified bundle. Keep the prior archive for rollback. Do not delete unrelated skills or production folders.
