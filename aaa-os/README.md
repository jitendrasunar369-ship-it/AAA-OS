# AAA OS

AAA OS is an experimental, Linux-based, AI-native operating system project.
The repository retains the upstream Linux kernel tree and develops the
distribution, desktop, and agent runtime in the separate `aaa-os/` directory.

## Repository layers

| Layer | Location | Current state |
|---|---|---|
| Linux kernel | Repository root | Upstream Linux source; no custom kernel changes yet |
| Distribution | `aaa-os/distribution/` | Debian Live image configuration and build script |
| Desktop | `aaa-os/ai-engine/src/aaa_ai/qml/` | Qt 6 / QML desktop prototype |
| Desktop bridge | `aaa-os/ai-engine/src/aaa_ai/desktop.py` | Live metrics and assistant connection |
| Agent runtime | `aaa-os/ai-engine/src/aaa_ai/` | Agent registry, workflow engine, allow-listed read-only tool |
| Tests | `aaa-os/ai-engine/tests/` and GitHub Actions | Runtime tests and desktop/distribution checks |

## Run the desktop on Linux

```bash
cd aaa-os/ai-engine
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e ".[desktop]"
aaa-desktop
```

## Build a bootable Debian Live ISO

Use a Debian 13 (Trixie) amd64 build machine. Install the packages listed in
`aaa-os/distribution/README.md`, then run:

```bash
sudo bash aaa-os/distribution/build-iso.sh
```

The build script creates an ISO in `.build/aaa-live-build`. Test it in QEMU
before attempting any physical installation. It does not write to USB drives.

## Engineering rules

- Keep AI orchestration in unprivileged user space, not in the kernel.
- Use explicit capability registration and least-privilege permissions.
- Require approval before adding file writes, software installation, system
  settings changes, or external communication.
- Never let model output grant its own permissions.
- Keep upstream kernel changes small, isolated, and justified by a real need.
- Validate each milestone in CI and QEMU before calling it complete.

## Current status

This is an early development system, not a finished OS. The desktop and
Debian Live build configuration have been added, but the ISO has not yet been
built or boot-tested. The live session currently uses XFCE as its base and
launches the AAA Qt application; AAA's own full desktop shell, installer,
updater, recovery flow, hardware validation, and signed releases remain future
milestones.
