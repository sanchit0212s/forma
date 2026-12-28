# Continuous browser recording

For an existing signed-in app, use the host capture procedure in [Record Demos](../../forma-record-demos/references/capture-execution.md). Plan the demonstration before recording, test the actual saved window capture, and preserve the raw take through its result. The fallback below is for isolated contexts, not a way to reuse the user’s browser login.

Use the host's supported browser recording feature when it fits. This portable fallback uses Playwright's documented video recording, in an isolated fresh browser context. It does not access the user's signed-in profile and records no tab/system audio.

Setup when needed: `uv run --with playwright python -m playwright install chromium ffmpeg`. Run with `uv run --with playwright python scripts/capture_page.py URL --out NEW_DIR --seconds 4`. An explicit `--actions actions.json` can contain observed-selector steps: `click`, `fill`, `scroll`, `wait`. Read `--help`; steps are bounded and there is no arbitrary JavaScript execution field. Only operate controls the user authorized. Do not infer permission for purchases, sending messages or account changes from a recording request.

The video starts before navigation and is saved only after context closure; the manifest records the page-ready and action event times. Trim the useful interaction with `forma-prepare-media`, preserving the capture manifest. The final screenshot helps inspect the end state but is not the recording itself. Compare captured result states with the intended demonstration.

Use test fixtures for validation, not a live account. A login-dependent workflow should use an authorized host capture path or a user-supplied recording. Record viewport, date, URL, actions and capture limitations. URLs/actions may contain private information: keep the capture project private and do not include its data in the skill distribution.

Official behavior: [Playwright video recording](https://playwright.dev/docs/videos). Installation and API availability do not prove audio capture or successful authentication.
