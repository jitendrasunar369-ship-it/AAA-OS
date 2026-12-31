# AAA OS 0.1 — Third-party licence register

This register records the principal upstream projects AAA OS 0.1 is designed to reuse. It is not a substitute for checking the exact package versions and licence notices shipped in a built image.

| Project / component | Role in AAA OS | Upstream licence | Notes |
|---|---|---|---|
| Ubuntu | Base operating system and package ecosystem | Mixed; component-specific | Ubuntu includes many separately licensed packages. Preserve each package's copyright and licence notices. |
| KDE Plasma | Desktop environment | Mixed, principally GPL-2.0-or-later and LGPL family | KDE Frameworks and applications have component-specific licences; audit the exact selected packages. |
| Block Goose | Agentic AI assistant / CLI | Apache-2.0 | Use the upstream project; do not copy its source into this repository. Preserve NOTICE and licence text if redistributing binaries or source. |
| Python | AAA OS runtime | PSF-2.0 | Runtime dependency, not vendored. |
| PySide6 / Qt for Python | Existing optional AAA desktop prototype | LGPL-3.0 / GPL-3.0 / commercial options, depending on distribution and module | Verify the chosen Qt modules and deployment obligations before shipping. |
| Linux kernel | Kernel source at repository root | GPL-2.0-only (with syscall interface exception and per-file notices) | Retain upstream COPYING and source headers. |

## AAA OS-authored code

The new Python workspace module and shell helpers are authored for this project. The Python package currently declares MIT in its project metadata. Confirm repository-wide licensing policy before making a release; the upstream Linux kernel remains under its own licence.

## Release checklist

- [ ] Generate a complete package-level SBOM for the exact Ubuntu/KDE image.
- [ ] Include all required copyright and licence files in the image.
- [ ] Check Qt/PySide deployment and dynamic-linking compliance for the chosen packaging method.
- [ ] Verify Goose version and Apache-2.0 notices for any redistributed artefact.
- [ ] Re-check upstream licences at the exact versions pinned for the release.
