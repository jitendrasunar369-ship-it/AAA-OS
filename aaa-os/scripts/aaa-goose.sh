#!/usr/bin/env bash
# Launch the separately installed Goose CLI without changing system state.
set -euo pipefail
if ! command -v goose >/dev/null 2>&1; then
  echo "Goose is not installed or is not on PATH." >&2
  echo "Read aaa-os/TODO-FOR-ME.md and use the official Block Goose instructions." >&2
  exit 127
fi
exec goose "$@"
