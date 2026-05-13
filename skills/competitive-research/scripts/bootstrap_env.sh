#!/usr/bin/env bash
set -euo pipefail

SKILL_DIR="/Users/hmi/.agents/skills/competitive-research"
REQ_FILE="$SKILL_DIR/requirements.txt"
FONT_DIR="$SKILL_DIR/assets/fonts"

echo "[bootstrap] skill dir: $SKILL_DIR"

if [[ ! -f "$REQ_FILE" ]]; then
  echo "[bootstrap] ERROR: requirements not found: $REQ_FILE" >&2
  exit 1
fi

if command -v uv >/dev/null 2>&1; then
  echo "[bootstrap] installing python deps via uv..."
  uv pip install -r "$REQ_FILE"
elif command -v pip3 >/dev/null 2>&1; then
  echo "[bootstrap] installing python deps via pip3..."
  pip3 install -r "$REQ_FILE"
else
  echo "[bootstrap] ERROR: neither uv nor pip3 found" >&2
  exit 1
fi

echo "[bootstrap] checking system tools..."
if command -v soffice >/dev/null 2>&1; then
  echo "  - soffice: OK"
else
  echo "  - soffice: MISSING (install LibreOffice)"
fi
if command -v pdftoppm >/dev/null 2>&1; then
  echo "  - pdftoppm: OK"
else
  echo "  - pdftoppm: MISSING (install poppler)"
fi

mkdir -p "$FONT_DIR"
echo "[bootstrap] optional font asset dir: $FONT_DIR"
echo "  Put .ttf/.otf here if needed for cross-machine consistency."

echo "[bootstrap] checking available CJK fonts via matplotlib..."
python3 - <<'PY'
import matplotlib.font_manager as fm

preferred = [
    "Microsoft YaHei", "微软雅黑",
    "PingFang SC",
    "Noto Sans CJK SC",
    "SimHei",
]
available = {f.name for f in fm.fontManager.ttflist}
found = [n for n in preferred if n in available]
if found:
    print("  - CJK font detected:", found[0])
else:
    print("  - CJK font NOT detected (QA may fail)")
PY

echo "[bootstrap] done."
