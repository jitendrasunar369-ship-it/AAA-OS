# AAA OS Agentic AI Engine — Foundation 0.2

This is the first working user-space agent automation foundation for AAA OS.
It is a small Python runtime designed to establish the architecture before
adding a model provider or broad system permissions.

## Current capabilities

- An agent registry describes available specialist agents.
- The built-in system assistant creates a structured task plan.
- A workflow engine tracks task states: pending, running, succeeded, failed,
  and cancelled.
- The automation runtime routes a small, explicit set of system-status intents.
- Tools must be registered in an allow-list and are read-only in this release.
- Unknown requests do not execute tools; they return available agent metadata.
- The CLI emits structured JSON containing workflow and task results.

## Run locally

Requires Python 3.10 or newer. From this directory:

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e .
aaa-ai "system status"
python -m unittest discover -s tests -v
```

## Architecture

```text
User request
    |
    v
AutomationRuntime (intent routing)
    |
    v
AgentRegistry -> specialist agent -> task plan
    |
    v
WorkflowEngine (task lifecycle and results)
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
permission and approval design, not by loosening this registry.

## Next milestones

1. Add a provider-neutral model interface for planning and language responses.
2. Validate model-generated plans against agent and tool schemas.
3. Add user approval, scoped permissions, cancellation, and durable audit events.
4. Add isolated worker processes and carefully scoped MCP adapters.
5. Integrate the runtime with the AAA OS desktop service.
6. Build and boot the Debian-based AAA OS image in QEMU.
