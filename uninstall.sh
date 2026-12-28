#!/usr/bin/env bash
# Removes Forma's skills and restores what they replaced. Nothing is deleted:
# the removed skill files move to ~/.forma/backups. Keys, fonts and preferences stay.
set -euo pipefail
FORMA="$HOME/.forma"; LIST="$FORMA/installed-skills"
[ -f "$LIST" ] || { echo "No Forma install list at $LIST. Nothing was changed."; exit 0; }
KEEP="$FORMA/backups/uninstalled-$(date +%Y%m%d%H%M%S)"; mkdir -p "$KEEP"
while IFS= read -r n; do
  [ -n "$n" ] || continue
  for where in claude codex; do
    l="$HOME/.$where/skills/$n"
    if [ -L "$l" ] && [ "$(readlink "$l")" = "$FORMA/skills/$n" ]; then
      rm "$l"
      # Restore the newest version of the user's own skill, if one was replaced.
      old=$(ls -d "$FORMA"/backups/*/"$where/$n" 2>/dev/null | tail -1 || true)
      [ -n "$old" ] && { mv "$old" "$l"; echo "  restored $l"; }
    fi
  done
  [ -d "$FORMA/skills/$n" ] && mv "$FORMA/skills/$n" "$KEEP/"
done < "$LIST"
rm "$LIST"
CM="$HOME/.claude/CLAUDE.md"
if [ -f "$CM" ] && grep -q "FORMA-BEGIN" "$CM" && grep -q "FORMA-END" "$CM"; then
  cp "$CM" "$KEEP/CLAUDE.md"; sed '/FORMA-BEGIN/,/FORMA-END/d' "$KEEP/CLAUDE.md" > "$CM"; echo "  removed the Forma block from $CM"
fi
echo "Forma removed. Skill files were kept in $KEEP."
echo "Remotion's own skills stay; remove them with: npx skills remove -g"
