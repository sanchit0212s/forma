---
name: forma-manage-project
description: Maintain recoverable assets, editable sequences, revisions, dependencies and handoffs for a video project without imposing project-management ceremony.
metadata:
  version: "0.2.2"
---

# Manage Project

Before this skill’s work, apply [Forma Guardian](../forma-guardian/SKILL.md) once for the active task. Reuse its requirement/skill/evidence record across specialist calls; check corrections and completion without restarting intake or loading irrelevant skills.

Keep a small `project.md` as the resumption point: brief and chosen treatment, relevant user constraints, current editable project path, active output/version, review state and next authorized step. Distinguish planned, implemented and inspected work. Do not make a full template mandatory for a one-file task.

For multi-part production, keep one current recording brief and a compact status per real artifact: script, acquired sources, raw takes, edited demo sequences, assembled cut and reviewed export. A raw recording is not a finished demo edit. Record each take’s starting/ending state, reruns, gaps and source-range map.

Separate originals, derivatives, generated material and exports. Keep source URLs, stable asset IDs/hashes, original filenames and transformation records. Prefer relative paths inside the project; external assets need explicit location/dependency notes. Never overwrite originals or rename the only source without updating references.

Use [project_state.py](scripts/project_state.py) to snapshot named project files and verify hashes after a move. It deliberately excludes unlisted files; include source manifests, editable source, dependency locks and necessary media, not credentials/caches. Snapshot an explicit inventory rather than recursively packaging a home directory. Verification proves listed files survived, not that another machine has all tools or fonts.

Before revisions, identify the user's referenced output and preserve it. Apply changes to the editable source, not only the final render. Record what changed and which findings were rechecked. For large projects a version-control commit or versioned project copy may be appropriate; do not create a repository merely for a trivial task.

For handoff, include dependency versions, fonts, asset usage evidence, color/timing conventions, current render command and unresolved resources. Run a relocation check and a representative rebuild when feasible. Keep private keys outside the package; configure them separately on the receiving host.

Store reusable preferences separately from project decisions through `forma-learn-preferences`. Read [state and handoff](references/workflows.md) for a minimal example and recovery procedure. Preserve unrelated user files and modified installed skills during package upgrades.
