#!/bin/bash
# Laptop setup: points ~/.claude at this clone. Safe to run again.
set -euo pipefail

repo="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# A space in an import path must be escaped with a backslash.
import="@${repo// /\\ }/CLAUDE.md"
memory="$HOME/.claude/CLAUDE.md"

mkdir -p "$HOME/.claude/skills"
touch "$memory"
if ! grep -qxF "$import" "$memory"; then
  printf '\n%s\n' "$import" >> "$memory"
fi

for skill in "$repo"/skills/*/; do
  name="$(basename "$skill")"
  target="$HOME/.claude/skills/$name"
  if [ -e "$target" ] && [ ! -L "$target" ]; then
    echo "Skipped $name: $target already exists and is not a link."
    continue
  fi
  ln -sfn "${skill%/}" "$target"
done

echo "Done. Run 'git pull' in $repo to update."
