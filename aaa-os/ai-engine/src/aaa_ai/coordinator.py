"""Small, deterministic coordinator used before model-driven planning exists."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from .tools import ToolRegistry


@dataclass(frozen=True)
class AgentResult:
    agent: str
    summary: str
    data: dict[str, Any]


class Coordinator:
    """Route a small set of explicit intents to registered specialist tools."""

    def __init__(self, tools: ToolRegistry) -> None:
        self._tools = tools

    def handle(self, request: str) -> AgentResult:
        normalized = request.strip().lower()
        if not normalized:
            return AgentResult("coordinator", "Please enter a request.", {})

        if normalized in {
            "system status",
            "check system",
            "show system information",
            "system info",
        }:
            data = self._tools.call("system.status")
            return AgentResult(
                "system-assistant",
                "Collected read-only system information.",
                data,
            )

        return AgentResult(
            "coordinator",
            "I do not have an approved workflow for that request yet.",
            {"available_tools": self._tools.describe()},
        )
