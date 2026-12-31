"""Qt desktop shell for the AAA OS agent runtime."""
from __future__ import annotations

import json
import os
import platform
import sys
import shutil
from pathlib import Path

from PySide6.QtCore import QObject, Property, Signal, Slot, QTimer, QUrl
from PySide6.QtGui import QGuiApplication
from PySide6.QtQml import QQmlApplicationEngine

from .agents import build_default_agents
from .automation import AutomationRuntime
from .system_agent import build_system_tools
from .workflow import WorkflowEngine


def _memory_percent() -> int:
    try:
        values = {}
        with open("/proc/meminfo", encoding="utf-8") as handle:
            for line in handle:
                key, value = line.split(":", 1)
                values[key] = int(value.strip().split()[0])
        total = values["MemTotal"]
        available = values.get("MemAvailable", values.get("MemFree", 0))
        return max(0, min(100, round((total - available) * 100 / total)))
    except (OSError, KeyError, ValueError):
        return 0


class DesktopBridge(QObject):
    """Small QML bridge; all actions go through the existing safe runtime."""

    changed = Signal()
    replyReady = Signal(str)

    def __init__(self) -> None:
        super().__init__()
        self._runtime = AutomationRuntime(
            agents=build_default_agents(),
            workflows=WorkflowEngine(build_system_tools()),
        )
        self._cpu = 0
        self._memory = _memory_percent()
        self._disk = self._disk_percent()
        self._last_cpu = self._read_cpu()
        self._timer = QTimer(self)
        self._timer.timeout.connect(self.refresh)
        self._timer.start(2000)
        self.refresh()

    @staticmethod
    def _disk_percent() -> int:
        disk = shutil.disk_usage("/")
        return round((disk.total - disk.free) * 100 / disk.total) if disk.total else 0

    @staticmethod
    def _read_cpu() -> tuple[int, int]:
        try:
            with open("/proc/stat", encoding="utf-8") as handle:
                fields = handle.readline().split()[1:]
            values = [int(item) for item in fields]
            return sum(values), values[3] + (values[4] if len(values) > 4 else 0)
        except (OSError, ValueError, IndexError):
            return 0, 0

    @Slot()
    def refresh(self) -> None:
        current = self._read_cpu()
        total_delta = current[0] - self._last_cpu[0]
        idle_delta = current[1] - self._last_cpu[1]
        self._last_cpu = current
        if total_delta > 0:
            self._cpu = max(0, min(100, round((1 - idle_delta / total_delta) * 100)))
        self._memory = _memory_percent()
        self._disk = self._disk_percent()
        self.changed.emit()

    @Property(int, notify=changed)
    def cpuUsage(self) -> int:
        return self._cpu

    @Property(int, notify=changed)
    def memoryUsage(self) -> int:
        return self._memory

    @Property(int, notify=changed)
    def diskUsage(self) -> int:
        return self._disk

    @Property(str, constant=True)
    def osName(self) -> str:
        return f"{platform.system()} {platform.release()}"

    @Property(str, constant=True)
    def architecture(self) -> str:
        return platform.machine()

    @Property(str, constant=True)
    def agentNames(self) -> str:
        names = [item["name"] for item in build_default_agents().describe()]
        return ", ".join(names)

    @Slot(str)
    def ask(self, request: str) -> None:
        response = self._runtime.handle(request)
        result = {"message": response.message}
        if response.workflow:
            result["workflow"] = {
                "id": response.workflow.workflow_id,
                "status": response.workflow.status.value,
                "tasks": [
                    {
                        "agent": task.agent,
                        "tool": task.tool,
                        "status": task.status.value,
                        "result": task.result,
                    }
                    for task in response.workflow.tasks
                ],
            }
        if response.agents:
            result["available_agents"] = list(response.agents)
        self.replyReady.emit(json.dumps(result, indent=2))


def main() -> int:
    app = QGuiApplication([])
    app.setApplicationName("AAA OS")
    engine = QQmlApplicationEngine()
    bridge = DesktopBridge()
    engine.rootContext().setContextProperty("aaa", bridge)
    qml_file = Path(__file__).parent / "qml" / "Main.qml"
    engine.load(QUrl.fromLocalFile(str(qml_file)))
    if not engine.rootObjects():
        return 1
    if "--smoke-test" in sys.argv:
        return 0
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
