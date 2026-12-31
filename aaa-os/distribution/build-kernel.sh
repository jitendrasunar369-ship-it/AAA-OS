#!/usr/bin/env bash
set -Eeuo pipefail

ROOT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../.." && pwd)"
OUT_DIR="${AAA_KERNEL_BUILD_DIR:-$ROOT_DIR/.build/kernel-amd64}"
JOBS="${AAA_BUILD_JOBS:-$(getconf _NPROCESSORS_ONLN)}"

if [[ $EUID -eq 0 ]]; then
    echo "Do not build the kernel as root. Run this script as a normal user." >&2
    exit 1
fi

for tool in make gcc flex bison bc perl; do
    command -v "$tool" >/dev/null 2>&1 || {
        echo "Missing build tool: $tool" >&2
        exit 1
    }
done

mkdir -p "$OUT_DIR"
make -C "$ROOT_DIR" O="$OUT_DIR" x86_64_defconfig
"$ROOT_DIR/scripts/config" --file "$OUT_DIR/.config" --set-str LOCALVERSION "-aaa"
"$ROOT_DIR/scripts/config" --file "$OUT_DIR/.config" --disable LOCALVERSION_AUTO
make -C "$ROOT_DIR" O="$OUT_DIR" olddefconfig
make -C "$ROOT_DIR" O="$OUT_DIR" -j"$JOBS" bindeb-pkg LOCALVERSION=-aaa

echo "Kernel Debian packages were generated next to: $OUT_DIR"
echo "Review the linux-image package and boot-test it in QEMU before distribution integration."
