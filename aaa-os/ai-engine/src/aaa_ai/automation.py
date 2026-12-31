"""Intent-to-agent automation orchestration for AAA OS."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any
from uuid import uuid4

from .agents import AgentRegistry
from .workflow import WorkflowEngine, WorkflowResult


@dataclass(frozen=True)
class AutomationResponse:
    message: str
    workflow: WorkflowResult | None = None
    agents: tuple[dict[str, str], ...] = ()


class AutomationRuntime:
    """Routes supported intents to agents and runs their declared workflows."""

    SYSTEM_INTENTS = {
        "system status",
        "check system",
        "show system information",
        "system info",
    }

    def __init__(self, agents: AgentRegistry, workflows: WorkflowEngine) -> None:
        self._agents = agents
        self._workflows = workflows

    def handle(self, request: str) -> AutomationResponse:
        normalized = request.strip().lower()
        if not normalized:
            return AutomationResponse("Please enter a request.")
        if normalized not in self.SYSTEM_INTENTS:
            return AutomationResponse(
                "No approved automation matches this request yet. "
                "No tools were executed.",
                agents=tuple(self._agents.describe()),
            )

        agent = self._agents.get("system-assistant")
        workflow_id = f"aaa-{uuid4().hex[:12]}"
        self._workflows.submit(workflow_id, agent.plan(request))
        result = self._workflows.run(workflow_id)
        return AutomationResponse(
            "System information workflow completed."
            if result.status.value == "succeeded"
            else f"Workflow ended with status: {result.status.value}.",
            workflow=result,
        )
