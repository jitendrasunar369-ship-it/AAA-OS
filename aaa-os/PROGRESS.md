# AAA OS 0.1 — Progress

## Scope
A user-space Ubuntu desktop layer built from maintained projects, with a cautious workspace assistant. This is not yet a standalone ISO or a replacement operating system.

## Working in source
- [x] Python workspace health check (read-only).
- [x] File-organisation preview for files directly inside a selected folder.
- [x] Explicit organisation command with no overwrite behavior.
- [x] Per-workspace JSONL activity log.
- [x] Undo journal and restore command.
- [x] Ubuntu/KDE/Goose readiness check that does not install packages or use sudo.
- [x] Goose launcher that delegates to an existing `goose` executable.
- [x] Initial third-party licence register.

## Tests
- Added unit tests for health, preview, organise/undo, collision handling, symlink skipping, activity logging, and invalid undo tokens.
- Added CLI entry point `aaa-os-v01`.
- **Not yet executed in this environment.** GitHub Actions validation is the next check; do not treat the test suite as passing until its run is green.

## Known limitations / failures
- KDE Plasma and Goose are detected/launched but not installed automatically. This is intentional because the project is operating without sudo or system changes.
- The current Qt desktop prototype is separate from the new workspace CLI; full KDE panel/shell integration is not implemented.
- File classification is extension-based and only examines top-level files. It does not recursively reorganise directories.
- Undo skips files whose original location has been occupied since the move.
- No LLM is allowed to autonomously move files in this milestone; the user explicitly runs the organise command.

## Next
1. Run unit tests and shell syntax checks in CI; fix failures within the agreed three-attempt limit.
2. Add a small GUI view for preview/apply/undo and activity history.
3. Connect Goose through an explicit user-triggered action and permission boundary.
4. Add a reproducible Ubuntu/KDE packaging path and virtual-machine smoke test.
5. Only after these checks, prepare a v0.1 release candidate.
