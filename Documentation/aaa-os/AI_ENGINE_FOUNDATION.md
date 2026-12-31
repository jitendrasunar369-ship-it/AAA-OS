# AAA OS AI Engine — Foundation Milestone

## Objective

Create the first testable user-space agent boundary without coupling AI logic
to the Linux kernel.

## Delivered in this milestone

The `aaa-os/ai-engine` package contains:

- a deterministic coordinator;
- an allow-listed tool registry;
- a read-only system information agent;
- a CLI for exercising the coordinator;
- unit tests using Python's standard library.

## Deliberate limitations

There is no model connection, autonomous planning loop, shell tool, privileged
operation, background daemon, or desktop integration yet. These are future
milestones and must be added behind explicit interfaces and tests.

## Acceptance checks

From `aaa-os/ai-engine`:

1. `PYTHONPATH=src python -m unittest discover -s tests -v` passes.
2. `PYTHONPATH=src python -m aaa_ai.cli "system status"` prints JSON.
3. An unknown request does not execute a tool.
4. The tool registry rejects a non-read-only tool.

## Next milestone

Introduce a provider-neutral model interface and a local-only Ollama adapter.
The coordinator must remain functional with no model installed, and model
responses must never bypass the tool registry or user approval boundary.
