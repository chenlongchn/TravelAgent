#!/usr/bin/env python
"""TravelAgent entrypoint."""

import asyncio
import os
import sys
from pathlib import Path

from dotenv import load_dotenv

from agent.cli import CLI, build_default_components


def main() -> int:
    load_dotenv()
    config_path = Path(os.environ.get("MCP_CONFIG_PATH", str(Path(__file__).parent / "mcp_config.json")))
    model = os.environ.get("ANTHROPIC_MODEL", "MiniMax-M3")
    client, orchestrator = build_default_components(
        config_path=str(config_path), model=model,
    )
    cli = CLI(client=client, orchestrator=orchestrator)
    asyncio.run(cli.run())
    return 0


if __name__ == "__main__":
    sys.exit(main())
