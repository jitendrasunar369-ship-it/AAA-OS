# AAA OS AI Engine — Foundation 0.1

This is the first user-space AI-engine scaffold for AAA OS. It is deliberately
small and deterministic: it establishes the coordinator/agent/tool boundary
before connecting a language model or granting agents broader capabilities.

## Current capabilities

- A coordinator routes a small, explicit set of system-status requests.
- A read-only system assistant reports basic OS, architecture, Python, CPU
  count, and root-disk capacity information.
- Tools must be registered in an allow-list.
- The registry rejects tools marked as non-read-only.
- Unknown requests do not execute commands; they return the available tool list.

## Run locally

Requires Python 3.10 or newer. From this directory:

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e .
aaa-ai "system status"
```

Run tests without third-party test dependencies:

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

## Security boundary

This prototype does not invoke a shell, modify files, use sudo, or access
remote services. Do not add arbitrary command execution as a shortcut. Future
tools should expose narrow operations, run unprivileged, validate inputs, and
require explicit approval for sensitive actions.

## Next milestones

1. Add a model-provider interface and optional local Ollama adapter.
2. Keep model output separate from tool authorization: model suggestions never
   grant permissions.
3. Add explicit approval states and an append-only audit event interface.
4. Add a small UI/API service only after the core behavior and tests are stable.
