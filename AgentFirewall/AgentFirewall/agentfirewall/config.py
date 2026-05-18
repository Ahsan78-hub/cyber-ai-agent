# agentfirewall/config.py

import os

CLAUDE_MODEL = "claude-sonnet-4-20250514"

ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")

RISK_ALLOW = 37
RISK_WARN = 71

MEMORY_WINDOW = 10
TOOLS_REAL = False