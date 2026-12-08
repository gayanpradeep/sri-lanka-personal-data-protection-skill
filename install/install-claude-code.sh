#!/usr/bin/env bash
# Installs/updates this skill into Claude Code's skills directory.
#
# Usage:
#   ./install-claude-code.sh                       # user scope (all projects)
#   ./install-claude-code.sh project /path/to/repo  # project scope
set -euo pipefail

SCOPE="${1:-user}"
PROJECT_PATH="${2:-$(pwd)}"
SKILL_NAME="sri-lanka-personal-data-protection"
SOURCE_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

if [ "$SCOPE" = "user" ]; then
    TARGET_ROOT="$HOME/.claude/skills"
elif [ "$SCOPE" = "project" ]; then
    TARGET_ROOT="$PROJECT_PATH/.claude/skills"
else
    echo "Unknown scope: $SCOPE (expected 'user' or 'project')" >&2
    exit 1
fi

TARGET_DIR="$TARGET_ROOT/$SKILL_NAME"

mkdir -p "$TARGET_ROOT"
rm -rf "$TARGET_DIR"
cp -R "$SOURCE_DIR" "$TARGET_DIR"
rm -rf "$TARGET_DIR/install" "$TARGET_DIR/.git"

echo "Installed '$SKILL_NAME' skill ($SCOPE scope) at $TARGET_DIR"
echo "Restart Claude Code (or start a new session) to pick it up."
