"""Stateful, permission-aware workflow runtime for AAA OS agents.

The runtime deliberately executes only registered read-only capabilities.
Model planning and write-capable tools can be added behind this boundary later.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from time import time
from typing import Any, Callable


class TaskStatus(str, Enum):
    PENDING = "pending"
    RUNNING = "running"
    SUCCEEDED = "succeeded"
    FAILED = "failed"
    CANCELLED = "cancelled"


@dataclass
class Task:
    task_id: str
    agent: str
    tool: str
    description: str
    status: TaskStatus = TaskStatus.PENDING
    result: dict[str, Any] = field(default_factory=dict)
    error: str | None = None
    created_at: float = field(default_factory=time)
    finished_at: float | None = None


@dataclass(frozen=True)
class WorkflowResult:
    workflow_id: str
    status: TaskStatus
    tasks: tuple[Task, ...]


class WorkflowEngine:
    """Runs a sequence of explicitly declared, allow-listed read-only tasks."""

    def __init__(self, tool_registry: Any) -> None:
        self._tools = tool_registry
        self._workflows: dict[str, list[Task]] = {}

    def submit(self, workflow_id: str, tasks: list[Task]) -> None:
        if not workflow_id or workflow_id in self._workflows:
            raise ValueError("Workflow ID must be non-empty and unique")
        if not tasks:
            raise ValueError("A workflow must contain at least one task")
        task_ids: set[str] = set()
        available = {item["name"] for item in self._tools.describe()}
        for task in tasks:
            if not task.task_id or task.task_id in task_ids:
                raise ValueError("Task IDs must be non-empty and unique")
            if task.tool not in available:
                raise ValueError(f"Tool is not allow-listed: {task.tool}")
            task_ids.add(task.task_id)
        self._workflows[workflow_id] = tasks

    def run(self, workflow_id: str) -> WorkflowResult:
        if workflow_id not in self._workflows:
            raise KeyError(f"Unknown workflow: {workflow_id}")
        tasks = self._workflows[workflow_id]
        for task in tasks:
            if task.status is TaskStatus.CANCELLED:
                continue
            task.status = TaskStatus.RUNNING
            try:
                task.result = self._tools.call(task.tool)
                task.status = TaskStatus.SUCCEEDED
            except Exception as exc:
                task.error = f"{type(exc).__name__}: {exc}"
                task.status = TaskStatus.FAILED
                task.finished_at = time()
                break
            task.finished_at = time()
        status = (
            TaskStatus.FAILED if any(t.status is TaskStatus.FAILED for t in tasks)
            else TaskStatus.CANCELLED if all(t.status is TaskStatus.CANCELLED for t in tasks)
            else TaskStatus.SUCCEEDED if all(t.status is TaskStatus.SUCCEEDED for t in tasks)
            else TaskStatus.CANCELLED
        )
        return WorkflowResult(workflow_id, status, tuple(tasks))

    def cancel(self, workflow_id: str) -> None:
        if workflow_id not in self._workflows:
            raise KeyError(f"Unknown workflow: {workflow_id}")
        for task in self._workflows[workflow_id]:
            if task.status is TaskStatus.PENDING:
                task.status = TaskStatus.CANCELLED

    def get(self, workflow_id: str) -> tuple[Task, ...]:
        if workflow_id not in self._workflows:
            raise KeyError(f"Unknown workflow: {workflow_id}")
        return tuple(self._workflows[workflow_id])
