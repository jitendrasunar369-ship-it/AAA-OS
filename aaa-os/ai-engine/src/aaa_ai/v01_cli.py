"""CLI for the AAA OS 0.1 workspace tools."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from .workspace import apply_organise, health_check, preview_organise, read_activity, undo_organise


def main() -> None:
    parser = argparse.ArgumentParser(prog="aaa-os-v01")
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("health", "preview", "organise", "activity"):
        command = sub.add_parser(name)
        command.add_argument("workspace", type=Path)
    undo = sub.add_parser("undo")
    undo.add_argument("workspace", type=Path)
    undo.add_argument("token")
    args = parser.parse_args()
    if args.command == "health":
        result = health_check(args.workspace)
    elif args.command == "preview":
        result = preview_organise(args.workspace)
    elif args.command == "organise":
        result = apply_organise(args.workspace)
    elif args.command == "activity":
        result = read_activity(args.workspace)
    else:
        result = undo_organise(args.workspace, args.token)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
