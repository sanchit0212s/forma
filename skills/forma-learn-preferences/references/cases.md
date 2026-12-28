# Scoped feedback cases

“Don't use a whoosh on this title” → project/scene correction. Do not persist “user dislikes all sound effects.”

“For all my videos, avoid loud transition sounds” → explicit general preference. “This energetic ad can have loud transitions” overrides it for that project, without deleting the general rule.

“Use Vox as the reference” → current treatment/reference; inspect the actual reference if needed. It does not mean voxel geometry or a permanent Vox house style.

A later “actually keep the quiet pause” supersedes an earlier “tighten this section” for that beat. Keep both statements with a supersedes link so another agent can understand the reversal.

“Viewers stayed longer on the animated version” without comparable analytics is an anecdote or hypothesis. Do not turn it into a measured causal rule.

CLI examples (use an actual user quote/context):

```text
python scripts/preferences.py add preferences.json --statement 'Avoid loud transition sounds' --scope general --source 'Explicit user feedback, date/context' --kind explicit
python scripts/preferences.py list preferences.json --scope general
python scripts/preferences.py add preferences.json --statement 'Use a quiet pause here' --scope project:film-one --source 'Current scene feedback' --kind explicit --supersedes RECORD_ID
```

Only supersede records in the same scope; a project override should coexist with a general preference. The helper preserves history and refuses an unknown ID. Current instructions still win even before a stored file is updated.
