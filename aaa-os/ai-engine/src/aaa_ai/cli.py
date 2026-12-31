"""Command-line entry point for the AAA OS agent automation runtime."""
from __future__ import annotations

import argparse
import json

from .agents import build_default_agents
from .automation import AutomationRuntime
from .system_agent import build_system_tools
from .workflow import WorkflowEngine


def main() -> None:
    parser = argparse.ArgumentParser(
        description="AAA OS agentic automation runtime (safe foundation)"
    )
    parser.add_argument("request", nargs="*", help='Try: "system status"')
    args = parser.parse_args()

    tools = build_system_tools()
    runtime = AutomationRuntime(
        agents=build_default_agents(),
        workflows=WorkflowEngine(tools),
    )
    response = runtime.handle(" ".join(args.request))
    payload = {"message": response.message}
    if response.workflow is not None:
        payload["workflow"] = {
            "id": response.workflow.workflow_id,
            "status": response.workflow.status.value,
            "tasks": [
                {
                    "id": task.task_id,
                    "agent": task.agent,
                    "tool": task.tool,
                    "status": task.status.value,
                    "result": task.result,
                    "error": task.error,
                }
                for task in response.workflow.tasks
            ],
        }
    if response.agents:
        payload["available_agents"] = list(response.agents)
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()
