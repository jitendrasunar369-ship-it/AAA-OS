# AAA OS Agentic AI Engine and Desktop — 0.2

This repository now contains a runnable Qt 6 desktop shell connected to the
Python agent automation runtime. The desktop is an early functional prototype,
not yet a complete Linux distribution or a replacement for a desktop session.

## Install and launch the desktop on Linux

Python 3.10+ is required. Install the optional desktop dependency:

```bash
cd aaa-os/ai-engine
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e ".[desktop]"
aaa-desktop
```

The desktop currently provides:
- Home dashboard with live CPU, memory, and root-disk usage.
- Assistant panel connected to the Python automation runtime.
- Agent workspace showing implemented and planned agents.
- Automation page to run the supported system-status workflow.
- System monitor and security/settings overview.

The current assistant supports the explicit `system status` workflow. Other
requests are rejected without running tools. The Files page is intentionally
not connected yet; this prototype does not access or modify user files.

## CLI

```bash
python -m pip install -e .
aaa-ai "system status"
python -m unittest discover -s tests -v
```

## Current architecture

```text
Qt 6 / QML desktop
        |
        v
DesktopBridge (Python / PySide6)
        |
        v
AutomationRuntime -> AgentRegistry -> WorkflowEngine
        |
        v
ToolRegistry (explicit read-only allow-list)
        |
        v
Operating-system information
```

## Security boundary

This version does not invoke a shell, modify files, use sudo, access remote
services, or let model output authorize tools. Only explicitly registered
read-only handlers can run. Unsupported requests are rejected without tool
execution. Future write-capable tools must be added through a separate
permission and approval design.

## Current limitations

- Only the system assistant and system-status workflow are implemented.
- Research, file, developer, and general automation agents are placeholders.
- There is no model provider, persistent memory, background daemon, or MCP
  integration yet.
- The desktop is a user-space application and is not integrated into a
  bootable AAA OS image.
- QML rendering and live GUI interaction still need runtime testing on Linux.
