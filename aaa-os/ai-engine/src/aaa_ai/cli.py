"""Command-line entry point for the AAA AI engine foundation."""
from __future__ import annotations

import argparse
import json

from .coordinator import Coordinator
from .system_agent import build_system_tools


def main() -> None:
    parser = argparse.ArgumentParser(
        description="AAA OS AI engine (safe foundation prototype)"
    )
    parser.add_argument(
        "request",
        nargs="*",
        help='Try: "system status"',
    )
    args = parser.parse_args()

    coordinator = Coordinator(build_system_tools())
    result = coordinator.handle(" ".join(args.request))
    print(json.dumps({
        "agent": result.agent,
        "summary": result.summary,
        "data": result.data,
    }, indent=2))


if __name__ == "__main__":
    main()
