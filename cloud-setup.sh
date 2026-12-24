#!/bin/bash
# Cloud setup: downloads the rules and skills into a Claude Code cloud session.
# Needs this repo to be public. Add each new skill's folder name to SKILLS.
SKILLS="plain-writing founding-designer"
BASE="${PROMPTS_BASE:-https://raw.githubusercontent.com/gastonrieder/prompts/main}"

fetch() {
  mkdir -p "$(dirname "$2")"
  curl -fsSL "$BASE/$1" -o "$2" || echo "Could not download $1" >&2
}

fetch CLAUDE.md "$HOME/.claude/CLAUDE.md"
for skill in $SKILLS; do
  fetch "skills/$skill/SKILL.md" "$HOME/.claude/skills/$skill/SKILL.md"
done

# Always succeed: a failed download should not stop the session from starting.
exit 0
