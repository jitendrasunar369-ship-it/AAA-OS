#!/usr/bin/env bash
# AAA OS 0.1 Ubuntu readiness check. Intentionally never invokes sudo or apt.
set -euo pipefail

if [[ ! -r /etc/os-release ]]; then
  echo "Cannot identify this Linux distribution." >&2
  exit 1
fi
. /etc/os-release
if [[ "${ID:-}" != "ubuntu" && "${ID_LIKE:-}" != *ubuntu* && "${ID_LIKE:-}" != *debian* ]]; then
  echo "AAA OS 0.1 setup helper targets Ubuntu-family systems; detected: ${PRETTY_NAME:-unknown}" >&2
  exit 2
fi

echo "AAA OS 0.1 — Ubuntu readiness"
echo "Distribution: ${PRETTY_NAME:-Ubuntu}"
if [[ "${XDG_CURRENT_DESKTOP:-}" == *KDE* || "${XDG_SESSION_DESKTOP:-}" == *plasma* ]]; then
  echo "KDE Plasma session: detected"
else
  echo "KDE Plasma session: not detected"
  echo "Manual step: install the Ubuntu KDE Plasma desktop package and select Plasma at login."
fi
if command -v goose >/dev/null 2>&1; then
  echo "Goose: detected ($(command -v goose))"
else
  echo "Goose: not detected"
  echo "Manual step: follow the official Block Goose installation guide; do not run an unreviewed installer."
fi
echo
echo "No packages were installed, no settings were changed, and no elevated command was run."
echo "See aaa-os/TODO-FOR-ME.md for manual installation and first-run steps."
