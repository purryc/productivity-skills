#!/usr/bin/env bash
set -euo pipefail

repo_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$repo_dir"

fail=0

echo "Checking forbidden credential file names..."
while IFS= read -r path; do
  [ -n "$path" ] || continue
  echo "FORBIDDEN FILE: $path"
  fail=1
done < <(
  find . \
    -path './.git' -prune -o \
    \( -name '.env' -o -name '.env.*' -o -name '*.pem' -o -name '*.key' -o -name '*.p12' -o -name 'id_rsa' -o -name 'id_ed25519' \) \
    -print
)

if command -v rg >/dev/null 2>&1; then
  echo "Scanning for credential-like values..."
  patterns=(
    'sk-[A-Za-z0-9_-]{20,}'
    'xox[baprs]-[A-Za-z0-9-]{20,}'
    'ghp_[A-Za-z0-9]{20,}'
    'github_pat_[A-Za-z0-9_]{20,}'
    'BEGIN [A-Z ]*PRIVATE KEY'
    '(OPENAI|ANTHROPIC|GOOGLE|GEMINI|GITHUB|SLACK)[A-Z0-9_]*KEY[[:space:]]*[:=][[:space:]]*["'\'']?[A-Za-z0-9_./+=:-]{12,}'
    '(api[_-]?key|secret|token|password)[[:space:]]*[:=][[:space:]]*["'\'']?[A-Za-z0-9_./+=:-]{16,}'
  )
  for pattern in "${patterns[@]}"; do
    if rg -n --hidden --pcre2 \
      --glob '!.git/**' \
      --glob '!scripts/secret_scan.sh' \
      --glob '!*.pptx' \
      --glob '!*.png' \
      --glob '!*.jpg' \
      --glob '!*.jpeg' \
      --glob '!*.webp' \
      "$pattern" .; then
      fail=1
    fi
  done
else
  echo "WARN: rg not found; using limited grep fallback"
  if grep -RInE 'sk-[A-Za-z0-9_-]{20,}|ghp_[A-Za-z0-9]{20,}|BEGIN [A-Z ]*PRIVATE KEY' . --exclude-dir=.git --exclude=secret_scan.sh; then
    fail=1
  fi
fi

if [ "$fail" -ne 0 ]; then
  echo "Secret scan failed"
  exit 1
fi

echo "Secret scan passed"
