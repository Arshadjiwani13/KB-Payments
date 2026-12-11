#!/usr/bin/env bash
# Build payments-kb.zip for upload as a claude.ai custom skill.
#
# Contents: SKILL.md + a slim kb/ (master index, every group-index.md,
# and only tier 0 / 1A documents with status CONVERTED_OK or OK).
# Check claude.ai's current skill upload size limit before uploading;
# pass --max-mb N to fail the build when the zip exceeds N MB.
#
# Usage: skill/build-claude-ai-zip.sh [--tiers "0 1A"] [--max-mb N] [--out path.zip]
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
KB="$ROOT/kb"
TIERS="0 1A"
MAX_MB=""
OUT="$ROOT/dist/payments-kb.zip"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --tiers)  TIERS="$2"; shift 2 ;;
    --max-mb) MAX_MB="$2"; shift 2 ;;
    --out)    OUT="$2"; shift 2 ;;
    *) echo "unknown option: $1" >&2; exit 2 ;;
  esac
done

[[ -f "$KB/_index/master-index.md" ]] || { echo "kb/_index/master-index.md not found: push the built KB into kb/ first" >&2; exit 1; }

STAGE="$(mktemp -d)"
trap 'rm -rf "$STAGE"' EXIT
DEST="$STAGE/payments-kb"
mkdir -p "$DEST/kb/_index"
cp "$ROOT/skill/payments-kb/SKILL.md" "$DEST/SKILL.md"
cp "$KB/_index/master-index.md" "$DEST/kb/_index/"

kept=0
for gdir in "$KB"/G[0-9][0-9]-*/; do
  [[ -d "$gdir/md" ]] || continue
  g="$(basename "$gdir")"
  mkdir -p "$DEST/kb/$g/md"
  [[ -f "$gdir/md/group-index.md" ]] && cp "$gdir/md/group-index.md" "$DEST/kb/$g/md/"
  for f in "$gdir"/md/*.md; do
    [[ "$(basename "$f")" == "group-index.md" ]] && continue
    # read tier and status from the YAML front-matter (first block only)
    meta="$(awk 'NR==1&&/^---/{m=1;next} m&&/^---/{exit} m{print}' "$f")"
    tier="$(printf '%s\n' "$meta" | sed -n 's/^tier:[[:space:]]*"\{0,1\}\([^"]*\)"\{0,1\}[[:space:]]*$/\1/p' | head -1)"
    status="$(printf '%s\n' "$meta" | sed -n 's/^status:[[:space:]]*"\{0,1\}\([^"]*\)"\{0,1\}[[:space:]]*$/\1/p' | head -1)"
    [[ "$status" == "CONVERTED_OK" || "$status" == "OK" ]] || continue
    for t in $TIERS; do
      if [[ "$tier" == "$t" ]]; then cp "$f" "$DEST/kb/$g/md/"; kept=$((kept+1)); break; fi
    done
  done
done

mkdir -p "$(dirname "$OUT")"
rm -f "$OUT"
(cd "$STAGE" && zip -qr "$OUT" payments-kb)
bytes="$(wc -c < "$OUT")"
mb="$(awk -v b="$bytes" 'BEGIN{printf "%.1f", b/1048576}')"
echo "Built $OUT: $kept documents (tiers: $TIERS), ${mb} MB"
if [[ -n "$MAX_MB" ]] && awk -v m="$mb" -v x="$MAX_MB" 'BEGIN{exit !(m>x)}'; then
  echo "Zip exceeds --max-mb $MAX_MB; narrow --tiers (e.g. \"0\") and rebuild" >&2
  exit 1
fi
