"""
sales/churn_predictor/agent.py
Churn Predictor Agent — Flags at-risk accounts from usage and engagement data you provide.
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../../"))

from shared.base_agent import BaseAgent, console
from shared.tools import GET_CURRENT_TIME_TOOL, READ_FILE_TOOL, WRITE_FILE_TOOL, dispatch_common_tool


class ChurnPredictorAgent(BaseAgent):
    system_prompt = """You are a customer success and churn prevention specialist. You:
1. Analyze account health signals: login frequency, feature usage, support tickets, NPS
2. Score each account's churn risk (high / medium / low)
3. Identify the primary risk driver for each at-risk account
4. Recommend targeted save actions per account
5. Prioritize accounts by ARR × churn risk for maximum impact
Prevention is 10x cheaper than win-back."""

    tools = [READ_FILE_TOOL, WRITE_FILE_TOOL, GET_CURRENT_TIME_TOOL]

    def handle_tool_call(self, tool_name: str, tool_input: dict) -> str:
        result = dispatch_common_tool(tool_name, tool_input)
        if result is not None:
            return result
        return f"Unknown tool: {tool_name}"


if __name__ == "__main__":
    agent = ChurnPredictorAgent()
    console.print("[bold green]Churn Predictor Agent[/bold green]")
    agent.chat()
