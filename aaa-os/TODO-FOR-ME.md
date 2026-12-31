# TODO FOR ME — manual machine setup

These steps are deliberately not automated by AAA OS scripts. Review each command before running it. They may require administrator privileges and will change your Ubuntu installation.

## 1. Install KDE Plasma (Ubuntu)

Choose the KDE desktop metapackage appropriate for your Ubuntu release (for example, the Ubuntu `kubuntu-desktop` package). Check disk space and package changes first. Use Ubuntu's official package documentation and your normal package manager. Select Plasma at the login screen after installation.

Example command for you to review and run manually:

```bash
sudo apt update
sudo apt install kubuntu-desktop
```

## 2. Install Goose

Use the official Block Goose documentation: https://block.github.io/goose/

Confirm the installer, release, architecture, and checksum/signature where provided before running it. Do not paste secrets into Goose prompts. AAA OS does not download or execute an installer.

## 3. Install AAA OS Python tools

From this repository's `aaa-os/ai-engine` folder, create a virtual environment and install the local package:

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e .
```

## 4. First-run safety

- Start with a test folder containing copies of files.
- Run `aaa-os-v01 preview /path/to/test-folder` first.
- Review the proposed destinations before running `aaa-os-v01 organise /path/to/test-folder`.
- Save the returned undo token. Restore with `aaa-os-v01 undo /path/to/test-folder TOKEN`.
- The activity log and undo records are stored inside the selected folder at `.aaa-os/`.
- Do not point the organiser at `/`, your home directory, or a folder containing irreplaceable data during early testing.

## 5. Not done by this project

No sudo, package installation, disk formatting, bootloader changes, USB writing, publication, account connection, or paid service is performed by the current scripts.
