#!/usr/bin/env bash
# Vikas Patel - Agent Skills Installer (Bash)
set -e

TARGET="${1:-global}"
CUSTOM_PATH="${2:-}"
SOURCE_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

if [ -n "$CUSTOM_PATH" ]; then
    DEST_DIR="$CUSTOM_PATH"
elif [ "$TARGET" = "global" ]; then
    DEST_DIR="$HOME/.gemini/config/skills"
else
    DEST_DIR="$(pwd)/.agents/skills"
fi

echo "Deploying Agent Skills to $DEST_DIR..."
mkdir -p "$DEST_DIR"

for skill in frontend-design loop-governor grounding-verifier frontier-harness chaos-breaker search-harness tui-harness; do
    if [ -d "$SOURCE_DIR/$skill" ]; then
        echo "  -> Copying $skill..."
        cp -r "$SOURCE_DIR/$skill" "$DEST_DIR/"
    fi
done

echo "Agent skills deployed successfully."
