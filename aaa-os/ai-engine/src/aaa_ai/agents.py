"""Specialist agent registry and built-in read-only system workflow."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable

from .workflow import Task


@dataclass(frozen=True)
class Agent:
    name: str
    description: str
    plan: Callable[[str], list[Task]]


class AgentRegistry:
    def __init__(self) -> None:
        self._agents: dict[str, Agent] = {}

    def register(self, agent: Agent) -> None:
        if not agent.name or agent.name in self._agents:
            raise ValueError("Agent name must be non-empty and unique")
        self._agents[agent.name] = agent

    def get(self, name: str) -> Agent:
        try:
            return self._agents[name]
        except KeyError as exc:
            raise KeyError(f"Unknown agent: {name}") from exc

    def describe(self) -> list[dict[str, str]]:
        return [
            {"name": agent.name, "description": agent.description}
            for agent in sorted(self._agents.values(), key=lambda item: item.name)
        ]


def build_default_agents() -> AgentRegistry:
    registry = AgentRegistry()

    def system_plan(request: str) -> list[Task]:
        return [
            Task(
                task_id="read-system-status",
                agent="system-assistant",
                tool="system.status",
                description="Collect basic, non-secret operating-system information.",
            )
        ]

    registry.register(
        Agent(
            name="system-assistant",
            description="Answers basic system-status questions using read-only tools.",
            plan=system_plan,
        )
    )
    return registry
