---
name: forma-evaluate-capabilities
description: Test Forma skills with focused scenarios and evidence, distinguishing operational correctness, perceptual support and editorial judgment from valid instructions or successful tool calls.
metadata:
  version: "0.2.2"
---

# Evaluate capability

Before this skill’s work, apply [Forma Guardian](../forma-guardian/SKILL.md) once for the active task. Reuse its requirement/skill/evidence record across specialist calls; check corrections and completion without restarting intake or loading irrelevant skills.

Name the uncertainty: activation, reasoning, perception, mechanics, handoff, failure behavior or portability. Choose the smallest realistic exercise exposing it. A full edit is not required. Read [cases](references/cases.md) and [assessment method](references/method.md).

State expected observable properties before reviewing outcomes. Test failures as well as success and include unfamiliar cases. Use controlled known events for technical/timing checks. For creative reasoning, assess evidence, coherence, suitability, prerequisites and tradeoffs; several answers may be defensible.

Inspect actual artifacts and sources rather than trusting self-reported confidence. Independent review helps when authorized; disclose same-agent review when that is what occurred. Do not spawn evaluators or upload private media automatically.

Validate metadata/links in the extracted package and execute changed helpers against small meaningful fixtures. Repeat checks only for changes, failures or unresolved concerns. Do not substitute matching prose or successful compilation for behavioral validation.

Record scenario, operation, outcome, evidence, pass/fail/partial/blocked state, limitations and corrective action under [contracts](references/contracts.md). Distinguish structure-valid, operation-checked, behavior-reviewed and production-observed. Wrong-source acceptance, fabricated inspection and changed factual meaning cannot be averaged away. Restrict claims to exercised scope. If a core function is unavailable, identify it as incomplete and continue useful independent checks rather than hiding it or expanding development indefinitely.
