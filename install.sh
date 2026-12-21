#!/usr/bin/env bash
# Install industry-radar into the skill discovery directories of supported agents.
# Single source of truth: this folder. Everything else is a symlink to it.
#
# Usage:  bash install.sh            # install into detected local directories
#         bash install.sh --uninstall
#
# Why: Agent Skills is an open standard (agentskills.io). The FORMAT is unified, but
# each client scans its own directory. `.agents/skills/` is the de-facto cross-client
# location (Codex, Cursor, Copilot, Gemini CLI, ...). Claude Code is the main exception
# and only scans `.claude/skills/`. GitHub Copilot also reads `.github/skills/`.
# So: keep one copy, symlink the rest. Do not copy (copies drift out of sync).

set -e
SRC="$(cd "$(dirname "$0")" && pwd)"
NAME="industry-radar"
UNINSTALL=0
[ "${1:-}" = "--uninstall" ] && UNINSTALL=1

link_one() {
  local target_dir="$1"
  [ -z "$target_dir" ] && return 0
  mkdir -p "$target_dir"
  local link="$target_dir/$NAME"
  if [ "$UNINSTALL" = 1 ]; then
    if [ -L "$link" ]; then rm "$link" && echo "removed $link"; fi
    return 0
  fi
  if [ -e "$link" ] && [ ! -L "$link" ]; then
    echo "SKIP $link (exists and is not a symlink — resolve manually)"; return 0
  fi
  if [ -L "$link" ]; then rm "$link"; fi
  ln -s "$SRC" "$link"
  echo "linked $link -> $SRC"
}

# Project-level (run from inside your repo)
link_one ".agents/skills"
link_one ".claude/skills"
link_one ".github/skills"
link_one ".cursor/skills"

# User-level (global, across projects)
link_one "$HOME/.agents/skills"
link_one "$HOME/.claude/skills"
link_one "$HOME/.copilot/skills"

echo "Done. Verify with /skills (Copilot, Codex) or the client's skills panel."
