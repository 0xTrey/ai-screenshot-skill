#!/usr/bin/env bash
set -euo pipefail

TARGET_DIR="${1:-$HOME/Documents/Screenshots}"

mkdir -p "$TARGET_DIR"
defaults write com.apple.screencapture location "$TARGET_DIR"
killall SystemUIServer >/dev/null 2>&1 || true

echo "macOS screenshots are now configured to save to:"
echo "  $TARGET_DIR"
echo
echo "Take a new screenshot to confirm the change."
