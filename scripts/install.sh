#!/usr/bin/env bash
# Usage: bash scripts/install.sh <category|all> <target-dir>
set -euo pipefail
cat="${1:-workflow}"; dest="${2:-./.agents/skills}"
root="$(cd "$(dirname "$0")/.." && pwd)/skills"
mkdir -p "$dest"
if [ "$cat" = "all" ]; then
  for c in "$root"/*/; do cp -r "$c"* "$dest"/ 2>/dev/null || true; done
else
  cp -r "$root/$cat"/*/ "$dest"/
fi
echo "Installed to $dest"
