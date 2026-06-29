"""Quick connectivity test for the MiniMax-M3 model via the Anthropic SDK.

Required env vars (the Anthropic SDK picks these up automatically):
    ANTHROPIC_API_KEY  — your MiniMax API key
    ANTHROPIC_BASE_URL — defaults to https://api.minimaxi.com/anthropic

You can set them in the PowerShell environment, or in `.env` in the project
root (python-dotenv is loaded if available).
"""

import os
import sys
from pathlib import Path

# Best-effort .env load. Safe to skip if python-dotenv isn't installed.
try:
    from dotenv import load_dotenv
    load_dotenv(Path(__file__).parent / ".env")
except ImportError:
    pass

import anthropic

# Fall back to the MiniMax endpoint so the script works without an explicit
# ANTHROPIC_BASE_URL in the shell — useful for repeat runs.
os.environ.setdefault("ANTHROPIC_BASE_URL", "https://api.minimaxi.com/anthropic")

if not os.getenv("ANTHROPIC_API_KEY"):
    sys.stderr.write(
        "Missing ANTHROPIC_API_KEY. Set it in the shell env or in `.env`.\n"
    )
    sys.exit(1)

client = anthropic.Anthropic()

message = client.messages.create(
    model="MiniMax-M3",
    max_tokens=1000,
    system="You are a helpful assistant.",
    messages=[
        {
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": "Hi, how are you?",
                }
            ],
        }
    ],
)

for block in message.content:
    if block.type == "thinking":
        print(f"Thinking:\n{block.thinking}\n")
    elif block.type == "text":
        print(f"Text:\n{block.text}\n")