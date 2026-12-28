#!/usr/bin/env bash
# Installs Forma for Claude Code. Usage: ./install.sh [--no-fonts] [--no-cli] [--no-remotion] [--codex]
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
FORMA="$HOME/.forma"; CSK="$HOME/.claude/skills"; XSK="$HOME/.codex/skills"
FONTS=1; CLI=1; REMOTION=1; CODEX=0
for a in "$@"; do case "$a" in
  --no-fonts) FONTS=0;; --no-cli) CLI=0;; --no-remotion) REMOTION=0;; --codex) CODEX=1;;
  *) echo "Unknown option: $a"; exit 2;; esac; done
STAMP=$(date +%Y%m%d%H%M%S); BK="$FORMA/backups/$STAMP"

# Put a link at $1 -> $2. Anything there that is not a link is moved to backup folder $3.
link(){
  mkdir -p "$(dirname "$1")"
  if [ -L "$1" ]; then rm "$1"; elif [ -e "$1" ]; then mkdir -p "$3"; mv "$1" "$3/"; echo "  backed up $1"; fi
  ln -s "$2" "$1"
}

echo "== Skills"
mkdir -p "$FORMA/skills" "$CSK" "$FORMA/benchmarks" "$FORMA/bin"
: > "$FORMA/installed-skills.new"
for d in "$HERE"/skills/*/; do
  n=$(basename "$d"); dst="$FORMA/skills/$n"
  if [ -d "$dst" ]; then
    if diff -rq "$d" "$dst" >/dev/null 2>&1; then rm -rf "$dst"
    else mkdir -p "$BK/forma"; mv "$dst" "$BK/forma/"; fi
  fi
  cp -R "${d%/}" "$dst"; echo "$n" >> "$FORMA/installed-skills.new"
  link "$CSK/$n" "$dst" "$BK/claude"
  [ "$CODEX" = 1 ] && link "$XSK/$n" "$dst" "$BK/codex"
done
mv "$FORMA/installed-skills.new" "$FORMA/installed-skills"
echo "  $(wc -l < "$FORMA/installed-skills" | tr -d ' ') skills installed"
[ -d "$BK" ] && echo "  previous versions kept in $BK"

echo "== Config"
[ -f "$FORMA/editorial-preferences.json" ] || cp "$HERE/templates/editorial-preferences.json" "$FORMA/"
cp "$HERE/templates/HOST.md" "$FORMA/HOST.md"
cp "$HERE/templates/benchmark-template.md" "$FORMA/benchmarks/"
cp "$HERE/bin/configure_credentials.py" "$FORMA/bin/"
CM="$HOME/.claude/CLAUDE.md"; touch "$CM"
if ! grep -q "FORMA-BEGIN" "$CM"; then { echo; cat "$HERE/templates/CLAUDE-snippet.md"; } >> "$CM"; echo "  added a short Forma block to $CM"; fi

if [ "$FONTS" = 1 ]; then
  echo "== Fonts"
  case "$(uname)" in Darwin) FD="$HOME/Library/Fonts";; *) FD="$HOME/.local/share/fonts/forma";; esac
  mkdir -p "$FD" "$FORMA/fonts-licenses"
  for f in "$HERE"/fonts/*.ttf; do [ -e "$FD/$(basename "$f")" ] || cp "$f" "$FD/"; done
  cp "$HERE"/fonts/licenses/* "$FORMA/fonts-licenses/"
  if command -v fc-cache >/dev/null; then fc-cache -f "$FD" >/dev/null 2>&1 || true; fi
fi

if command -v npm >/dev/null; then
  if [ "$CLI" = 1 ]; then
    echo "== HyperFrames and Remotion command-line tools"
    npm i -g hyperframes @remotion/cli remotion || echo "  could not install them; later run: npm i -g hyperframes @remotion/cli remotion"
  fi
  if [ "$REMOTION" = 1 ]; then
    echo "== Remotion's official skills"
    npx --yes skills add remotion-dev/skills --global --agent claude-code --skill '*' --yes </dev/null >"$FORMA/remotion-install.log" 2>&1 \
      && echo "  installed" || echo "  could not fetch them; later run: npx skills add remotion-dev/skills -g -a claude-code"
  fi
fi

echo "== Tool check"
miss=0
need(){ if command -v "$1" >/dev/null; then echo "  ok  $1"; else echo "  MISSING $1 -> $2"; miss=1; fi; }
need ffmpeg "macOS: brew install ffmpeg. Linux: use your package manager"
need ffprobe "comes with FFmpeg"
need node "install Node 22.19 or newer from https://nodejs.org"
need npm "comes with Node"
PY=""
for p in python3 python3.15 python3.14 python3.13 python3.12 python3.11 python3.10 /opt/homebrew/bin/python3 /usr/local/bin/python3; do
  if command -v "$p" >/dev/null && "$p" -c 'import sys;sys.exit(sys.version_info<(3,10))' 2>/dev/null; then PY=$p; break; fi; done
if [ -n "$PY" ]; then echo "  ok  Python 3.10+ ($PY)"; else echo "  MISSING Python 3.10+ -> https://www.python.org/downloads/"; miss=1; PY=python3; fi

echo
echo "Forma is installed."
[ "$miss" = 1 ] && echo "First install the missing tools listed above."
echo "1. Add your free keys, in your own terminal:  $PY ~/.forma/bin/configure_credentials.py"
echo "2. Start a new Claude Code session and type:  /forma"
