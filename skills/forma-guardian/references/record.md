# Guardian record and checks

Keep `.forma/guardian.json` under the active project for file-based production/revision work. Maintain it at meaningful milestones, not every tool call. It is a small accountable record, not an alternative editing application. For a bounded advisory response without a project, use the same logic in a short working note and omit this helper.

The record binds requirements to loaded skills and existing evidence. Evidence can be an inspected media manifest, timecoded review, render report, source ledger or final artifact. A report must describe what was actually checked and identify its subject/version; hashing a report does not verify its assertions. Save remote upload/access responses as local receipts without credentials. Do not save API keys, authenticated bearer links or unnecessary private data in this record.

Example shape (replace every example value with the real task's information):

```json
{
  "task": "Revise the agreed cut with an explanatory battery comparison",
  "skills": [
    {"name": "forma-guardian", "sha256": "hash of the SKILL.md actually read", "application": "Checked coverage and repair evidence"},
    {"name": "forma-design-motion", "sha256": "hash of the SKILL.md actually read", "application": "Authored proportional bars timed to the spoken comparison"},
    {"name": "forma-review-cut", "sha256": "hash of the SKILL.md actually read", "application": "Inspected the revised sequence and its entry/exit"}
  ],
  "requirements": [
    {"id": "battery-explanation", "request": "Explain the battery figures visually, preserving the agreed narration", "skills": ["forma-design-motion", "forma-review-cut"], "state": "done", "evidence": [
      {"path": "review/battery-review.md", "sha256": "hash of this inspected evidence file", "what": "Timecoded review identifies the export hash, chart scale and narration alignment"}
    ]}
  ],
  "findings": []
}
```

Requirements have unique IDs, nonempty request text, owning skills and state `pending`, `blocked` or `done`. Include all current user requirements, including an accessible delivery when requested; the helper cannot infer missing ones. Skills contain the SHA-256 of the exact SKILL.md read and a concrete application. Use real content hashes (Python `hashlib.sha256(path.read_bytes()).hexdigest()`), never the example descriptions above. References/tool skills still need to be read when called for; these are reviewed substantively, not all logged as separate Forma skills.

Evidence paths are relative to the project root and must identify nonempty local files, with SHA-256 and a description. Existing absolute source locations can be described inside a project evidence report; never copy private originals solely to satisfy a checker. A changed file or instruction invalidates its recorded hash: reread/review, then update the record, rather than merely refreshing hashes to hide drift. Findings use `id`, `issue`, `state` (`open` or `resolved`); resolved findings additionally need a nonempty `repair` and checked `evidence` in the same format. Do not erase unresolved findings when resuming.

Run from any directory, using the real installed/bundled helper path:

```sh
python3 <forma-guardian>/scripts/check_guardian.py <project>/.forma/guardian.json --project <project> --stage plan
python3 <forma-guardian>/scripts/check_guardian.py <project>/.forma/guardian.json --project <project> --stage deliver
```

The helper discovers its sibling skills relative to itself; `--skills-root` can select another install. Plan checks routing, instruction freshness and any evidence already asserted. Pending requirements/open findings may remain at plan time; do not proceed with actions they block. Deliver additionally rejects pending/blocked requirements and open findings. Nonzero exit means the record is malformed, stale or incomplete. Output explicitly says **record check**, never “editorial quality passed.” Do not use it to certify the semantics of an application note, an omitted requirement, or the actual quality of evidence.
