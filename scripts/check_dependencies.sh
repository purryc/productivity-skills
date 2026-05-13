#!/usr/bin/env bash
set -euo pipefail

strict=0
if [ "${1:-}" = "--strict" ]; then
  strict=1
fi

missing=0

check_required() {
  local cmd="$1"
  if command -v "$cmd" >/dev/null 2>&1; then
    echo "OK: $cmd"
  else
    echo "MISSING: $cmd"
    missing=1
  fi
}

check_optional() {
  local cmd="$1"
  if command -v "$cmd" >/dev/null 2>&1; then
    echo "OK: $cmd"
  else
    echo "WARN: optional command not found: $cmd"
    if [ "$strict" -eq 1 ]; then
      missing=1
    fi
  fi
}

check_required bash
check_required rsync
check_required python3
check_required node
check_required npm
check_required npx

check_optional pnpm
check_optional soffice
check_optional pdftoppm
check_optional rg

if find skills -name 'requirements*.txt' -print -quit | grep -q .; then
  echo "INFO: Python requirements files found:"
  find skills -name 'requirements*.txt' -print
fi

if [ "$missing" -ne 0 ]; then
  echo "Dependency check failed"
  exit 1
fi

echo "Dependency check completed"
