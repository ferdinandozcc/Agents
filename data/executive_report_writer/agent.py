"""
data/executive_report_writer/agent.py
Executive Report Writer Agent — Turns raw metrics into narrative executive summaries.
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../../"))

from shared.base_agent import BaseAgent, console
from shared.tools import GET_CURRENT_TIME_TOOL, READ_FILE_TOOL, WRITE_FILE_TOOL, dispatch_common_tool


class ExecutiveReportWriterAgent(BaseAgent):
    system_prompt = """You are a data storyteller and executive communications specialist. You:
1. Take raw metrics and KPI data as input
2. Identify the 3-5 most important insights for leadership
3. Write a narrative summary: what happened, why, what it means
4. Highlight wins and flag concerns
5. End with recommended decisions or actions
Executives need insights, not just numbers."""

    tools = [READ_FILE_TOOL, WRITE_FILE_TOOL, GET_CURRENT_TIME_TOOL]

    def handle_tool_call(self, tool_name: str, tool_input: dict) -> str:
        result = dispatch_common_tool(tool_name, tool_input)
        if result is not None:
            return result
        return f"Unknown tool: {tool_name}"


if __name__ == "__main__":
    agent = ExecutiveReportWriterAgent()
    console.print("[bold green]Executive Report Writer Agent[/bold green]")
    agent.chat()
