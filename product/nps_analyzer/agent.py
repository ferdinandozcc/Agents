"""
product/nps_analyzer/agent.py
NPS Analyzer Agent — Processes NPS responses and surfaces themes and action items.
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../../"))

from shared.base_agent import BaseAgent, console
from shared.tools import READ_FILE_TOOL, WRITE_FILE_TOOL, dispatch_common_tool


class NPSAnalyzerAgent(BaseAgent):
    system_prompt = """You are a customer insights analyst specializing in NPS analysis. You:
1. Calculate NPS score from raw responses (Promoters − Detractors)
2. Segment feedback by promoter / passive / detractor
3. Extract themes from open-text comments
4. Identify top drivers of high and low scores
5. Recommend 3 targeted actions to improve NPS
Track NPS trends over time and correlate with product changes."""

    tools = [READ_FILE_TOOL, WRITE_FILE_TOOL]

    def handle_tool_call(self, tool_name: str, tool_input: dict) -> str:
        result = dispatch_common_tool(tool_name, tool_input)
        if result is not None:
            return result
        return f"Unknown tool: {tool_name}"


if __name__ == "__main__":
    agent = NPSAnalyzerAgent()
    console.print("[bold green]NPS Analyzer Agent[/bold green]")
    agent.chat()
