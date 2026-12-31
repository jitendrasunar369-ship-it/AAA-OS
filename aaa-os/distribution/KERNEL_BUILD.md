# Building the AAA OS fork kernel

The repository root is an upstream Linux kernel source tree. This script
provides a reproducible starting point for an amd64 kernel build with an
`-aaa` local version suffix.

## Build dependencies (Debian 13)

```bash
sudo apt install build-essential bc bison flex libssl-dev libelf-dev   dwarves perl rsync
```

Run as a normal user (not root):

```bash
bash aaa-os/distribution/build-kernel.sh
```

The script uses the upstream `x86_64_defconfig`, changes the local version,
and invokes `bindeb-pkg`. Output is written under `.build/kernel-amd64`
and its parent directory.

This is a first kernel build, not a custom AAA kernel feature set. No kernel
subsystem has been modified yet. Keep the first build close to upstream so
bootability and regressions can be measured before adding device or security
changes. The generated kernel must be boot-tested in QEMU before it is used
in the live ISO builder.
