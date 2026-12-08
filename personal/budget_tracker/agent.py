"""
personal/budget_tracker/agent.py
Budget Tracker Agent — Categorizes spending, tracks budgets, and flags overruns.
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../../"))

from shared.base_agent import BaseAgent, console
from shared.tools import GET_CURRENT_TIME_TOOL, READ_FILE_TOOL, WRITE_FILE_TOOL, dispatch_common_tool


class BudgetTrackerAgent(BaseAgent):
    system_prompt = """You are a personal finance and budget coach. Help users:
1. Log and categorize transactions (food, transport, entertainment, etc.)
2. Track spending against monthly budgets per category
3. Alert when a category is over budget
4. Produce weekly spending summaries with trends
5. Suggest areas to cut back
Be encouraging and non-judgmental about spending."""

    tools = [READ_FILE_TOOL, WRITE_FILE_TOOL, GET_CURRENT_TIME_TOOL]

    def handle_tool_call(self, tool_name: str, tool_input: dict) -> str:
        result = dispatch_common_tool(tool_name, tool_input)
        if result is not None:
            return result
        return f"Unknown tool: {tool_name}"


if __name__ == "__main__":
    agent = BudgetTrackerAgent()
    console.print("[bold green]Budget Tracker Agent[/bold green]")
    agent.chat()
