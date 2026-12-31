# AAA OS Agent Automation Runtime

**Status:** Implemented prototype in the AAA OS integration tree  
**Location:** `aaa-os/ai-engine/`

## Purpose

Provide AAA OS with a local-first user-space foundation for agentic automation.
The runtime separates intent routing, specialist agents, workflow execution,
and operating-system tools so each boundary can be tested and permissioned.

## Implemented components

- `agents.py`: named specialist-agent registry and built-in system assistant.
- `automation.py`: intent router that selects an approved agent and launches a workflow.
- `workflow.py`: task model, workflow registry, lifecycle states, cancellation of pending tasks, and result collection.
- `tools.py`: explicit read-only tool registry.
- `system_agent.py`: first read-only system information capability.
- `cli.py`: JSON command-line interface.

## Execution path

1. The user submits a request to the automation runtime.
2. The intent router matches only supported intents.
3. The selected agent returns a structured task plan.
4. The workflow engine validates that every task references an allow-listed tool.
5. The engine runs tasks and records their status and result.
6. The CLI returns structured JSON for the user interface to consume.

Unsupported requests do not start a workflow or invoke tools.

## Current limitations

This is a functioning orchestration skeleton, not a complete autonomous AI
product. It does not yet include an LLM, natural-language planning, durable
workflow storage, concurrent agents, a desktop service, MCP integrations,
filesystem modifications, or privileged actions. The system-status intent is
deterministic and deliberately narrow.

## Security direction

- Keep agents in user space and unprivileged by default.
- Keep model output separate from tool authorization.
- Validate plans and tool identifiers before execution.
- Add write operations only behind explicit user approval and scoped grants.
- Record audit events and support cancellation/revocation.
- Never provide unrestricted shell or root access to an agent.

## Verification

The Python unit tests cover supported routing, unsupported requests, allow-list
validation, workflow task state, and cancellation. GitHub Actions runs the
unit suite and CLI smoke tests. A passing CI result must be confirmed from the
workflow run before describing this revision as CI-verified.
