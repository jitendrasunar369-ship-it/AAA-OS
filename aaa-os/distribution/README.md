# AAA OS distribution builder

This directory contains the first reproducible Debian Live image definition.
It is the beginning of the installable/bootable distribution layer, not yet a
finished custom distribution.

## Target

- Debian 13 (Trixie), amd64
- Debian Live boot environment
- XFCE desktop session as the stable first desktop base
- AAA OS Qt desktop launcher
- Python agent engine and Qt/QML runtime packages

## Build on a Debian 13 build machine

Install the build tools:

```bash
sudo apt update
sudo apt install live-build debootstrap xorriso squashfs-tools   grub-pc-bin grub-efi-amd64-bin mtools
```

From the repository root:

```bash
sudo bash ./aaa-os/distribution/build-iso.sh
```

The script stages the current AI engine source into the live filesystem,
configures Debian Live, and builds an ISO under `.build/aaa-live-build`.
The script intentionally does not write to a USB drive or install onto a disk.

## Build the AAA OS fork kernel\n\nThe repository root is the Linux kernel source. A separate initial amd64 Debian-package build is available:\n\n```bash\nsudo apt install build-essential bc bison flex libssl-dev libelf-dev dwarves perl rsync\nbash aaa-os/distribution/build-kernel.sh\n```\n\nThis creates a kernel package with an `-aaa` version suffix. It is not yet wired into the ISO builder: first boot-test the kernel in QEMU and validate its drivers before replacing the Debian live kernel.\n\n## First boot

Boot the ISO in a virtual machine first. Log into the XFCE session and launch
**AAA OS** from the applications menu. The launcher creates an isolated Python
virtual environment and installs the local AAA OS desktop package on first run.

## Current limitations

- The image build has not yet been executed or validated in CI.
- XFCE is the base session; the AAA QML application is launched as an app,
  not yet the complete window manager / desktop shell.
- The live ISO is not yet a tested installer for persistent disk installation.
- Hardware support, secure boot, accessibility, upgrades, recovery, and signed
  release images still require implementation and testing.
