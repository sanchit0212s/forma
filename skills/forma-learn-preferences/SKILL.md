---
name: forma-learn-preferences
description: Persist and apply editorial feedback at its actual project, format or general scope, preserving reversals and avoiding invented taste rules.
metadata:
  version: "0.2.2"
---

# Learn Preferences

Before this skill’s work, apply [Forma Guardian](../forma-guardian/SKILL.md) once for the active task. Reuse its requirement/skill/evidence record across specialist calls; check corrections and completion without restarting intake or loading irrelevant skills.

Classify feedback before storing it: explicit instruction, project choice, observed defect, inferred taste or measured outcome. Save the user's actual wording and context. “No loud whoosh here” is local; “never use loud whooshes in my videos” is general. Do not infer a permanent preference from one successful edit or from what the assistant chose.

Keep a portable inspectable `preferences.json` outside the distributed default skills, with entries containing id, statement, scope, source/date, explicit-or-inferred status, exceptions, supersedes and active state. Keep relevant preference records separate from unrelated personal information and credentials. For one project, a small section of project.md is enough.

Use [preferences.py](scripts/preferences.py) to add, list and supersede structured records. The helper requires explicit scope and never promotes inferred feedback to a command. Read its help. Match scope before applying: project preferences affect that project; format/channel/brand preferences require the matching context; a general preference can still be overridden by the current instruction.

New explicit instructions outrank older ones. Preserve superseded history while marking it inactive. If feedback is ambiguous, apply the narrow local correction and retain the wording rather than inventing a global rationale. Ask only if scope materially affects the current job; do not interrupt every correction with a memory question.

When a correction reveals a reusable workflow defect, update the relevant skill and its example/check. Separate craft preference from factual/tool correctness. User corrections about official sourcing and excerpt pacing are workflow lessons; a demo-led style chosen for one film is not a global rule.

Read [preference cases](references/cases.md). Return only consequential stored changes and where they apply. Preferences must remain inspectable, reversible and subordinate to the current request.
