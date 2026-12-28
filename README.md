# Forma

**Turn Claude into a video editor.** Forma is a skill for Claude Code. You describe the video; Claude plans the story, builds the motion graphics, cuts footage, does the voiceover, captions and sound, then looks at its own frames and fixes what is weak before it hands you the file.

## Install

Open Claude Code, paste this and press Enter:

```text
Install this: https://github.com/sanchit0212s/forma
Clone it, read the README, run the installer for my system, install any missing tools it lists, then tell me how to add my keys.
```

When it finishes, start a new session and type `/forma`.

<details><summary>Install it yourself</summary>

You need [Claude Code](https://code.claude.com/docs/en/setup), FFmpeg, [Node 22.19 or newer](https://nodejs.org) and Python 3.10 or newer. The installer checks for them.

Mac or Linux:

```bash
git clone https://github.com/sanchit0212s/forma forma && cd forma && ./install.sh
```

Windows PowerShell:

```powershell
git clone https://github.com/sanchit0212s/forma forma; cd forma
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass -Force
.\install.ps1
```

Options: `--no-fonts`, `--no-cli`, `--no-remotion`, `--codex` (Windows: `-NoFonts`, `-NoCli`, `-NoRemotion`, `-Codex`).

The installer copies skills to `~/.forma`, links them into `~/.claude/skills`, adds a short block to `~/.claude/CLAUDE.md`, installs 63 open-licence fonts, and installs the HyperFrames and Remotion tools. Anything it replaces is backed up.
</details>

## Add your free keys

Run this in your own terminal. Typing stays hidden, and keys stay on your computer. Never paste a key into a chat.

```bash
python3 ~/.forma/bin/configure_credentials.py
```

If your `python3` is older than 3.10, use the command the installer prints. On Windows: `py -3 $HOME\.forma\bin\configure_credentials.py`

| Key | What it adds | Cost |
| --- | --- | --- |
| [**Groq**](https://console.groq.com/keys) (recommended) | Transcription, captions, English voiceover | Free plan with daily limits |
| [**Gemini**](https://aistudio.google.com/apikey) (optional) | Claude can watch your footage; longer voiceovers and more languages | Free tier in supported countries |

- **Groq voiceover needs one extra click:** accept the voice model's terms [here](https://console.groq.com/playground?model=canopylabs%2Forpheus-v1-english). Its free daily voice limit suits short scripts; use Gemini for longer ones.
- **Gemini's free tier is not private.** Google may use what you send to improve its products, so keep client and private footage off it. AI Studio also has country and age limits.
- Limits change. See [Groq limits](https://console.groq.com/docs/rate-limits), [Gemini pricing](https://ai.google.dev/gemini-api/docs/pricing) and [Gemini regions](https://ai.google.dev/gemini-api/docs/available-regions).

Forma also works without keys for silent motion graphics and edits that need no transcript or voice. Check saved keys with `--check`.

## Use it

Type `/forma` and brief it as you would a human editor:

- `/forma make a 30-second launch video for my app. Screenshots are in ./shots`
- `/forma cut this interview into three vertical clips with captions`
- `/forma here is a video I love. Study it and tell me what makes it work`

Tell it what you like and dislike. It saves your taste in `~/.forma/editorial-preferences.json` and applies it next time. When an edit is your best yet, say “make this my benchmark”.

Claude usage is separate, and a detailed video can use a lot of it. Results depend on your brief and material, so review the video before you publish.

## What is inside

- **24 Forma skills:** direction, story, footage analysis, picture, motion, sound, colour, delivery, and a review that scores the finished frames.
- **HyperFrames skills** by HeyGen, bundled under Apache 2.0.
- **Remotion skills**, fetched from Remotion during install. Remotion is free for individuals and small companies; [larger companies need a licence](https://www.remotion.dev/docs/license).

## Update or remove

Update: `git pull`, then run the installer again. Your keys, preferences and benchmarks stay.

Remove: `./uninstall.sh` or `.\uninstall.ps1`. Skills you had before are restored.

Forma is free under the [MIT licence](LICENSE). Bundled third-party work keeps its own licences, listed in [THIRD_PARTY.md](THIRD_PARTY.md).
