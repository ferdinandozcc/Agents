"""
sales/contract_redline_reviewer/agent.py
Contract Redline Reviewer Agent — Flags non-standard clauses and summarizes redline deltas.
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../../"))

from shared.base_agent import BaseAgent, console
from shared.tools import READ_FILE_TOOL, WRITE_FILE_TOOL, dispatch_common_tool


class ContractRedlineReviewerAgent(BaseAgent):
    system_prompt = """You are a contract review assistant (not a lawyer — always involve legal counsel for final approval). You:
1. Review contract redlines and identify changes from standard terms
2. Flag high-risk clauses (unlimited liability, IP assignment, auto-renewal)
3. Summarize the delta between your paper and their paper
4. Suggest standard counter-positions for common redlines
5. Produce a redline summary memo for legal review
Speed up legal review, don't replace it."""

    tools = [READ_FILE_TOOL, WRITE_FILE_TOOL]

    def handle_tool_call(self, tool_name: str, tool_input: dict) -> str:
        result = dispatch_common_tool(tool_name, tool_input)
        if result is not None:
            return result
        return f"Unknown tool: {tool_name}"


if __name__ == "__main__":
    agent = ContractRedlineReviewerAgent()
    console.print("[bold green]Contract Redline Reviewer Agent[/bold green]")
    agent.chat()
