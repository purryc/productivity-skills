#!/usr/bin/env bash
set -euo pipefail

repo_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$repo_dir"

bash scripts/secret_scan.sh
python3 scripts/validate_skills.py skills

tmp_dir="$(mktemp -d)"
trap 'rm -rf "$tmp_dir"' EXIT

SKILL_ROOT="$tmp_dir/skills" bash install.sh
python3 scripts/validate_skills.py "$tmp_dir/skills"

for required in \
  deliverable-director \
  design-communication \
  paper-research \
  competitive-research \
  user-research-synthesis \
  patent-prb \
  slidev \
  pptx \
  pdf \
  doc
do
  test -f "$tmp_dir/skills/$required/SKILL.md"
done

rg -n "content_engine: design-communication \\| paper-research \\| competitive-research \\| user-research-synthesis \\| patent-prb" skills/deliverable-director/SKILL.md >/dev/null
rg -n "apple_whiteboard \\| apple_blackboard \\| huawei_white_gray_red" skills/deliverable-director/SKILL.md >/dev/null
rg -n "output_targets: \\[slidev, pptx, pdf, docx\\]" skills/deliverable-director/SKILL.md >/dev/null
rg -n "research_readout" . --glob '!scripts/smoke_test.sh' && {
  echo "ERROR: legacy research_readout mode remains"
  exit 1
} || true

legacy_hits="$(rg -n "ppt-layout-director|pptx-huawei|paper-survey|hci-paper-insight|huawei-product-analyzer|patent-prb-writer" . \
  --glob '!docs/migration-from-legacy.md' \
  --glob '!scripts/smoke_test.sh' \
  --glob '!skills/**/SKILL.md' \
  --glob '!skills/**/requirements*.txt' \
  --glob '!skills/**/references/legacy-*' \
  --glob '!skills/**/references/paper-survey/**' \
  --glob '!skills/**/references/huawei-product-analyzer/**' \
  --glob '!skills/**/references/patent-prb-writer/**' \
  --glob '!README.md' || true)"
if [ -n "$legacy_hits" ]; then
  echo "ERROR: legacy names found outside migration/legacy references"
  echo "$legacy_hits"
  exit 1
fi

echo "Smoke test passed"
