"""Read-only system information tools."""
from __future__ import annotations

import os
import platform
import shutil
from typing import Any

from .tools import Tool, ToolRegistry


def get_system_status() -> dict[str, Any]:
    """Return a small, non-secret system summary."""
    disk = shutil.disk_usage(os.path.abspath(os.sep))
    return {
        "platform": platform.system(),
        "release": platform.release(),
        "architecture": platform.machine(),
        "python": platform.python_version(),
        "cpu_count": os.cpu_count(),
        "root_disk": {
            "total_bytes": disk.total,
            "free_bytes": disk.free,
        },
    }


def build_system_tools() -> ToolRegistry:
    registry = ToolRegistry()
    registry.register(
        Tool(
            name="system.status",
            description="Read basic operating-system and disk-capacity information.",
            handler=get_system_status,
        )
    )
    return registry
