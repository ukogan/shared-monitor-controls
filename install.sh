#!/bin/sh
# Installs m1ddc (if missing) and copies lgctl to ~/.local/bin.
# Creates an example config if none exists. Safe to re-run.
set -e
DIR="$(cd "$(dirname "$0")" && pwd)"

[ -x /opt/homebrew/bin/m1ddc ] || brew install m1ddc

mkdir -p "$HOME/.local/bin"
cp "$DIR/lgctl" "$HOME/.local/bin/lgctl"
echo "Installed: $HOME/.local/bin/lgctl"

CONF_DIR="$HOME/.config/shared-monitor-controls"
if [ ! -f "$CONF_DIR/config" ]; then
  mkdir -p "$CONF_DIR"
  cp "$DIR/config.example" "$CONF_DIR/config"
  echo "Created:   $CONF_DIR/config (edit to change codes or levels)"
fi
