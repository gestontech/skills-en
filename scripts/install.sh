#!/usr/bin/env bash
# Install skills into a folder an agent can read.
# Usage: bash scripts/install.sh <category|all> <target-dir>
# Example: bash scripts/install.sh workflow ./.agents/skills
set -euo pipefail

if [ "$#" -ne 2 ]; then
  echo "Usage: bash scripts/install.sh <category|all> <target-dir>" >&2
  exit 2
fi

category="$1"
target="$2"
root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
skills="$root/skills"

if [ "$category" = "all" ]; then
  sources=("$skills"/*/)
else
  if [ ! -d "$skills/$category" ]; then
    echo "Unknown category: $category" >&2
    echo "Available:" >&2
    ls "$skills" >&2
    exit 1
  fi
  sources=("$skills/$category/")
fi

mkdir -p "$target"
count=0
for src in "${sources[@]}"; do
  for dir in "$src"*/; do
    [ -f "${dir}SKILL.md" ] || continue
    name="$(basename "$dir")"
    rm -rf "${target:?}/$name"
    cp -R "$dir" "$target/$name"
    count=$((count + 1))
  done
done

echo "✓ Installed to $target ($count skills)"
