#!/usr/bin/env bash
set -euo pipefail

repo_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
skill_root="${SKILL_ROOT:-$HOME/.agents/skills}"

if [ ! -d "$repo_dir/skills" ]; then
  echo "ERROR: skills/ directory not found under $repo_dir" >&2
  exit 1
fi

mkdir -p "$skill_root"

for skill_dir in "$repo_dir"/skills/*; do
  [ -d "$skill_dir" ] || continue
  [ -f "$skill_dir/SKILL.md" ] || {
    echo "Skipping $(basename "$skill_dir"): no SKILL.md"
    continue
  }

  name="$(basename "$skill_dir")"
  rm -rf "$skill_root/$name"
  mkdir -p "$skill_root/$name"
  rsync -a \
    --exclude='.DS_Store' \
    --exclude='__pycache__/' \
    --exclude='*.pyc' \
    --exclude='.pytest_cache/' \
    --exclude='node_modules/' \
    --exclude='output/' \
    --exclude='tmp/' \
    --exclude='.tmp*/' \
    "$skill_dir/" "$skill_root/$name/"
  echo "Installed $name -> $skill_root/$name"
done

echo "Done. Restart or refresh your agent runtime if it does not detect new skills immediately."
