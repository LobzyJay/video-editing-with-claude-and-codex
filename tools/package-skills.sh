#!/usr/bin/env bash
# Zip each skill into dist/ for uploading to Claude Desktop or claude.ai.
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p dist
for dir in skills/*/; do
  name="$(basename "$dir")"
  rm -f "dist/$name.zip"
  (cd skills && zip -qr "../dist/$name.zip" "$name" -x '*.DS_Store')
  echo "made dist/$name.zip"
done
