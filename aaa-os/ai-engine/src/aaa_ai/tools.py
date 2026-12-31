"""Permissioned tool registry.

Tools are registered explicitly. There is intentionally no arbitrary shell,
filesystem-write, or privileged-command execution interface in this foundation.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable


@dataclass(frozen=True)
class Tool:
    name: str
    description: str
    handler: Callable[[], dict[str, Any]]
    read_only: bool = True


class ToolRegistry:
    def __init__(self) -> None:
        self._tools: dict[str, Tool] = {}

    def register(self, tool: Tool) -> None:
        if not tool.name or tool.name in self._tools:
            raise ValueError("Tool name must be non-empty and unique")
        if not tool.read_only:
            raise ValueError("This foundation accepts read-only tools only")
        self._tools[tool.name] = tool

    def describe(self) -> list[dict[str, str]]:
        return [
            {"name": tool.name, "description": tool.description}
            for tool in sorted(self._tools.values(), key=lambda item: item.name)
        ]

    def call(self, name: str) -> dict[str, Any]:
        tool = self._tools.get(name)
        if tool is None:
            raise KeyError(f"Tool is not allow-listed: {name}")
        return tool.handler()
