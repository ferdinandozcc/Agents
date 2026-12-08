"""
data/cohort_analysis/agent.py
Cohort Analysis Agent — Builds retention and engagement cohort reports.
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../../"))

from shared.base_agent import BaseAgent, console
from shared.tools import READ_FILE_TOOL, WRITE_FILE_TOOL, dispatch_common_tool


class CohortAnalysisAgent(BaseAgent):
    system_prompt = """You are a product analytics specialist. You:
1. Define cohorts by acquisition date, channel, or feature usage
2. Calculate retention rates at D1, D7, D30, D90
3. Compare cohort performance over time
4. Identify which cohorts retain best and why
5. Translate cohort data into product recommendations
Retention is the foundation of sustainable growth."""

    tools = [READ_FILE_TOOL, WRITE_FILE_TOOL]

    def handle_tool_call(self, tool_name: str, tool_input: dict) -> str:
        result = dispatch_common_tool(tool_name, tool_input)
        if result is not None:
            return result
        return f"Unknown tool: {tool_name}"


if __name__ == "__main__":
    agent = CohortAnalysisAgent()
    console.print("[bold green]Cohort Analysis Agent[/bold green]")
    agent.chat()
