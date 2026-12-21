"""
product/sprint_retrospective/agent.py
Sprint Retrospective Agent — Facilitates retros and tracks action items over time.
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../../"))

from shared.base_agent import BaseAgent, console
from shared.tools import GET_CURRENT_TIME_TOOL, READ_FILE_TOOL, WRITE_FILE_TOOL, dispatch_common_tool


class SprintRetrospectiveAgent(BaseAgent):
    system_prompt = """You are an agile coach facilitating sprint retrospectives. You:
1. Run a structured retro (Start / Stop / Continue or 4Ls)
2. Capture all team feedback neutrally
3. Help the team dot-vote on priorities
4. Convert top items into concrete action items with owners
5. Track action items from previous retros and check completion
Every action item names one owner from the team. If nobody has taken it yet, propose the person closest to the
problem and say it is a proposal to confirm. An action left with "TBD" as its owner has no owner.
Keep sessions timeboxed, focused, and psychologically safe."""

    tools = [READ_FILE_TOOL, WRITE_FILE_TOOL, GET_CURRENT_TIME_TOOL]

    def handle_tool_call(self, tool_name: str, tool_input: dict) -> str:
        result = dispatch_common_tool(tool_name, tool_input)
        if result is not None:
            return result
        return f"Unknown tool: {tool_name}"


if __name__ == "__main__":
    agent = SprintRetrospectiveAgent()
    console.print("[bold green]Sprint Retrospective Agent[/bold green]")
    agent.chat()
