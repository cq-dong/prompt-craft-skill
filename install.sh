#!/usr/bin/env bash
set -euo pipefail

SKILL_NAME="prompt-craft"
SRC_DIR="$(cd "$(dirname "$0")" && pwd)"
TARGETS=()

for arg in "$@"; do
  case "$arg" in
    --claude) TARGETS+=("$HOME/.claude/skills/$SKILL_NAME") ;;
    --codex) TARGETS+=("$HOME/.codex/skills/$SKILL_NAME") ;;
    --agents) TARGETS+=("$HOME/.agents/skills/$SKILL_NAME") ;;
    *)
      echo "Usage: $0 [--claude] [--codex] [--agents]" >&2
      exit 1
      ;;
  esac
done

if [ ${#TARGETS[@]} -eq 0 ]; then
  TARGETS=("$HOME/.claude/skills/$SKILL_NAME" "$HOME/.codex/skills/$SKILL_NAME")
fi

for target in "${TARGETS[@]}"; do
  mkdir -p "$(dirname "$target")"
  if [ -L "$target" ]; then
    unlink "$target"
  elif [ -d "$target" ]; then
    echo "Skip existing directory: $target (remove manually if you want to symlink)" >&2
    continue
  fi
  ln -s "$SRC_DIR" "$target"
  echo "Installed $SKILL_NAME -> $target"
done
