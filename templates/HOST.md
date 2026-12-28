# Forma installation (portable package)

Read the installed `forma/SKILL.md`, then `forma-guardian/SKILL.md` for video work, and route to the relevant `forma-*` specialists. Skills are siblings under `~/.forma/skills`, linked into Claude's personal `~/.claude/skills` directory. Resolve scripts and references relative to their owning `SKILL.md`.

Read `~/.forma/editorial-preferences.json`, the workspace's `editorial-preferences.json` and the active project's `preferences.json` if present. Apply only the stated scopes. Read `DRAFT-STATUS.md` before continuing a project; delivery does not imply approval. New explicit feedback supersedes older instructions. No fixed channel style or universal template.

HyperFrames and Remotion are both supported; use the project's engine. Use `forma/references/dependencies.md` to check readiness before work. Helper scripts need Python 3.10+. In Windows PowerShell, use `py -3` or `python` and paths under `%USERPROFILE%\.forma\skills`; on macOS and Linux, use `python3` and `~/.forma/skills`. Do not claim audiovisual review from transcript-only inspection.

Premium craft bar: read `skills/forma-premium-finish/SKILL.md` for every video task; it is mandatory.

Keys: Groq (recommended: transcription and voiceover), Gemini (optional: watching footage, longer voiceover), AssemblyAI (optional: speaker labels). If a needed key is missing, ask the user to run `python3 ~/.forma/bin/configure_credentials.py` in their own terminal; never ask for a key in chat. Gemini's free tier may use submitted content to improve Google's products, so do not send private or client footage through it without agreement. Keys live in private environment variables or `~/.config/forma/credentials.json`. On Windows, the equivalent file path is `%USERPROFILE%\.config\forma\credentials.json`. Never print keys or share them. No sending, outreach or publication without the user's authorization.

Benchmarks the user has approved live in `~/.forma/benchmarks/`; read the matching one before a new video.

Forma is a video editor, not an asset library: do not bulk-download or bundle old media; open only what the active edit needs.
