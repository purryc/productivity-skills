#!/usr/bin/env bash
set -euo pipefail

repo_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
skill_root="${SKILL_ROOT:-$HOME/.agents/skills}"

mkdir -p "$skill_root"

for skill_dir in "$repo_dir"/skills/*; do
  [ -d "$skill_dir" ] || continue
  name="$(basename "$skill_dir")"
  rm -rf "$skill_root/$name"
  mkdir -p "$skill_root/$name"
  rsync -a \
    --exclude='.DS_Store' \
    --exclude='__pycache__/' \
    --exclude='*.pyc' \
    "$skill_dir/" "$skill_root/$name/"
  echo "Installed $name -> $skill_root/$name"
done

echo "Done. Restart or refresh your agent runtime if it does not detect new skills immediately."

