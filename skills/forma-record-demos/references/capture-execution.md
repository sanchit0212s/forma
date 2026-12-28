# Host capture execution

Use current host documentation for UI APIs and recorder controls. Do not embed machine-specific coordinates, stale window IDs, account names or keyboard assumptions in the skill. Existing tools in Operate Tools provide silent isolated-page recording; use the host's native recording path for an existing signed-in app.

## Before a production take

1. Prepare the correct account, conversation, window size, view and application state. Keep private sidebars, notifications, other tabs and existing messages outside the intended framing. Draft prompts outside the recorded surface. Do not alter security settings for a cleaner shot.
2. Select the exact window/source. Avoid a camera overlay unless the treatment needs one. Determine whether screen-only, app sound or microphone is required. Save the original settings before reversible changes.
3. Record a short trial containing actual motion: typing harmless text, scrolling or a reversible UI interaction. Stop, locate the actual file, probe it and inspect its moving content. A screenshot of the correct browser is not proof that the recorder is targeting it.
4. Check readable resolution and aspect, steady motion, audio if required, and recorder encoding statistics. On constrained hardware, close only task-owned unnecessary processes, avoid concurrent rendering, and use a suitable available encoder. Verify an adjusted setting with another short trial. Do not assume a nominal 30 fps file has no skipped frames.

## Production take

Record brief → acknowledgment → work/progress → completed handover → opened result, according to the planned card. A demo may naturally navigate within its app; exploratory switching into research tabs, terminal, recorder or unrelated chats should happen off-take. A window-bound recorder can allow off-screen orchestration, but verify that it continues to capture the target.

Wait in bounded intervals while an asynchronous job runs. Keep user updates concise and external to the recorded conversation. Observe without changing the view where possible. Stop at the planned result or a real blocker, not at a fixed arbitrary timeout. If the job is stuck, diagnose before issuing another instruction. Mark that intervention in the log. Never leave a recorder running indefinitely after abandoning the task.

Preserve evidence of what the product actually did. Internal agent assertions are claims until verified. A generated website opened on the agent's computer establishes a delivered preview; it does not by itself establish that every form, layout or download works.

## Saved-file acceptance

Use media inspection and delivery helpers already supplied by Forma. Verify duration and streams, decode selected action spans and the file as appropriate, and inspect actual motion through relevant boundaries. For encoding lag, examine the affected action spans. Reject or repeat essential footage when changes are missing or unreadable; static waits may remain usable despite repeated frames. Do not smooth invented frames into evidence.

Record the original path, take identity, capture window/viewport, included sound, start/end states, interruptions, inspection coverage and selected in/out ranges. Keep private logs separate from public exports. Restore temporary settings. Raw footage, a cut demo and a finished film are different completion states; report exactly which exists.

## Regression situations

- The automation screenshot shows the app, but the recorded file shows the editor: fix the capture target before the full run.
- The agent says “working” and later returns a file: wait for the handover, open the file and show its relevant result before stopping.
- The recorder reports substantial encoding loss: inspect motion and fix capture settings before promising a clean take.
- A task can only run locally: do not script a laptop-off cloud demonstration of that task.
- User narration is missing: finish independent demonstrations, source selects and an editable provisional assembly; request only the missing footage in one brief.
- A test fails: preserve the failure and revise the story or repeat an explicitly logged take. Do not ask another agent to fake the successful UI state.
