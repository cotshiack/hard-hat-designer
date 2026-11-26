#!/usr/bin/env bash
# Build the release zips from the committed state (HEAD).
#   dist/hard-hat-<version>.zip   whole plugin (Upload plugin, Claude Code)
#   dist/zip-<version>/<skill>.zip one skill per zip (claude.ai skill upload)
# Usage: scripts/package.sh [output-dir]   (default: dist)
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
cd "$root"
python3 scripts/check.py
if [ -n "$(git status --porcelain)" ]; then
  echo "Uncommitted changes: the zips are built from HEAD and will not include them." >&2
fi
version="$(python3 -c 'import json;print(json.load(open(".claude-plugin/plugin.json"))["version"])')"
out="${1:-dist}"
mkdir -p "$out/zip-$version"
out="$(cd "$out" && pwd)"
rm -f "$out/hard-hat-$version.zip" "$out/zip-$version"/*.zip
git archive --format=zip -o "$out/hard-hat-$version.zip" HEAD
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
git archive HEAD skills | tar -x -C "$tmp"
for dir in "$tmp"/skills/*/; do
  name="$(basename "$dir")"
  (cd "$tmp/skills" && zip -qr -X "$out/zip-$version/$name.zip" "$name")
done
echo "Built $out/hard-hat-$version.zip and $(ls "$out/zip-$version" | wc -l) skill zips in $out/zip-$version"
