#!/usr/bin/env bash
set -Eeuo pipefail

ROOT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../.." && pwd)"
DIST_DIR="$ROOT_DIR/aaa-os/distribution"
CONFIG_DIR="$DIST_DIR/config"
ENGINE_DIR="$ROOT_DIR/aaa-os/ai-engine"
WORK_DIR="${AAA_LIVE_BUILD_DIR:-$ROOT_DIR/.build/aaa-live-build}"

if [[ $EUID -ne 0 ]]; then
    echo "Run this script with sudo on Debian 13 (Trixie)." >&2
    exit 1
fi
if ! command -v lb >/dev/null 2>&1; then
    echo "live-build is required. Install it with: apt install live-build" >&2
    exit 1
fi

mkdir -p "$CONFIG_DIR/includes.chroot/opt/aaa-os"
rm -rf "$CONFIG_DIR/includes.chroot/opt/aaa-os/ai-engine"
cp -a "$ENGINE_DIR" "$CONFIG_DIR/includes.chroot/opt/aaa-os/ai-engine"
chmod 0755 "$CONFIG_DIR/includes.chroot/usr/local/bin/aaa-os-launcher"
chmod 0755 "$CONFIG_DIR/hooks/live/0100-install-aaa-os.hook.chroot"

mkdir -p "$WORK_DIR"
rm -rf "$WORK_DIR/config"
mkdir -p "$WORK_DIR/config"
cp -a "$CONFIG_DIR/." "$WORK_DIR/config/"
cd "$WORK_DIR"
lb config noauto \
    --mode debian \
    --distribution trixie \
    --architectures amd64 \
    --archive-areas "main contrib non-free-firmware" \
    --binary-images iso-hybrid \
    --debian-installer live \
    --apt-recommends true \
    --bootappend-live "boot=live components username=aaa hostname=aaa-os"

lb build
echo "Build finished. Check $WORK_DIR for the ISO image."
