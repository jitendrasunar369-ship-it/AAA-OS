"""AAA OS 0.1 safe workspace utilities: health, organise, activity and undo.

All filesystem changes are limited to a user-selected workspace. No shell
commands, elevated privileges, recursive moves, overwrites or symlink traversal.
"""
from __future__ import annotations

import json
import os
import platform
import shutil
import time
import uuid
from pathlib import Path
from typing import Any

CATEGORIES = {
    "Documents": {".pdf", ".doc", ".docx", ".odt", ".txt", ".md", ".rtf"},
    "Images": {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".bmp"},
    "Audio": {".mp3", ".wav", ".flac", ".ogg", ".m4a"},
    "Video": {".mp4", ".mkv", ".mov", ".avi", ".webm"},
    "Archives": {".zip", ".tar", ".gz", ".bz2", ".xz", ".7z"},
    "Code": {".py", ".js", ".ts", ".html", ".css", ".json", ".yml", ".yaml", ".sh"},
}
META_DIR = ".aaa-os"


def _workspace(path: str | Path) -> Path:
    root = Path(path).expanduser().resolve(strict=True)
    if not root.is_dir():
        raise ValueError("Workspace must be an existing directory")
    return root


def _meta(root: Path) -> Path:
    folder = root / META_DIR
    if folder.is_symlink():
        raise ValueError("AAA OS metadata directory must not be a symlink")
    folder.mkdir(mode=0o700, exist_ok=True)
    if folder.resolve().parent != root:
        raise ValueError("AAA OS metadata directory escaped the workspace")
    return folder


def _append_event(root: Path, action: str, details: dict[str, Any]) -> None:
    event = {"time": int(time.time()), "action": action, "details": details}
    with (_meta(root) / "activity.jsonl").open("a", encoding="utf-8") as stream:
        stream.write(json.dumps(event, sort_keys=True) + "\n")


def health_check(path: str | Path) -> dict[str, Any]:
    root = _workspace(path)
    usage = shutil.disk_usage(root)
    report = {
        "status": "ok" if usage.free > 512 * 1024 * 1024 else "warning",
        "platform": platform.platform(),
        "python": platform.python_version(),
        "workspace": str(root),
        "disk_total_bytes": usage.total,
        "disk_free_bytes": usage.free,
        "disk_free_percent": round(usage.free / usage.total * 100, 1) if usage.total else 0,
    }
    _append_event(root, "health_check", {"status": report["status"]})
    return report


def preview_organise(path: str | Path) -> list[dict[str, str]]:
    root = _workspace(path)
    plan: list[dict[str, str]] = []
    for item in sorted(root.iterdir(), key=lambda p: p.name.casefold()):
        if item.name.startswith(".") or not item.is_file() or item.is_symlink():
            continue
        category = next((name for name, extensions in CATEGORIES.items()
                         if item.suffix.lower() in extensions), "Other")
        destination = root / category / item.name
        if destination.exists():
            continue
        plan.append({"source": item.name, "destination": f"{category}/{item.name}"})
    return plan


def apply_organise(path: str | Path) -> dict[str, Any]:
    root = _workspace(path)
    plan = preview_organise(root)
    moved: list[dict[str, str]] = []
    for entry in plan:
        source = root / entry["source"]
        destination = root / entry["destination"]
        if destination.parent.is_symlink():
            continue
        destination.parent.mkdir(exist_ok=True)
        # Re-check immediately before moving; never overwrite or follow symlinks.
        if (source.is_symlink() or not source.is_file() or destination.exists()
                or destination.parent.resolve().parent != root):
            continue
        os.rename(source, destination)
        moved.append(entry)
    token = uuid.uuid4().hex
    journal = {"token": token, "moves": moved}
    (_meta(root) / f"undo-{token}.json").write_text(
        json.dumps(journal, indent=2), encoding="utf-8"
    )
    _append_event(root, "organise", {"token": token, "moved": len(moved)})
    return {"token": token, "moved": moved, "count": len(moved)}


def undo_organise(path: str | Path, token: str) -> dict[str, Any]:
    root = _workspace(path)
    if not token.isalnum() or len(token) != 32:
        raise ValueError("Invalid undo token")
    journal_path = _meta(root) / f"undo-{token}.json"
    if not journal_path.is_file():
        raise ValueError("Undo record not found")
    journal = json.loads(journal_path.read_text(encoding="utf-8"))
    restored: list[str] = []
    skipped: list[str] = []
    for entry in reversed(journal["moves"]):
        source = root / entry["destination"]
        destination = root / entry["source"]
        # Resolve parents to prevent journal paths escaping the workspace.
        if root not in source.resolve().parents or root not in destination.parent.resolve().parents and destination.parent != root:
            raise ValueError("Undo record contains an unsafe path")
        if source.is_file() and not source.is_symlink() and not destination.exists():
            os.rename(source, destination)
            restored.append(entry["source"])
        else:
            skipped.append(entry["source"])
    _append_event(root, "undo", {"token": token, "restored": len(restored), "skipped": len(skipped)})
    return {"restored": restored, "skipped": skipped}


def read_activity(path: str | Path, limit: int = 50) -> list[dict[str, Any]]:
    root = _workspace(path)
    if limit < 1 or limit > 500:
        raise ValueError("limit must be between 1 and 500")
    log = root / META_DIR / "activity.jsonl"
    if not log.exists():
        return []
    lines = log.read_text(encoding="utf-8").splitlines()[-limit:]
    return [json.loads(line) for line in lines]
