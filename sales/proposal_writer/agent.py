"""
sales/proposal_writer/agent.py
Proposal Writer Agent — Drafts customized sales proposals from templates and deal context.
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../../"))

from shared.base_agent import BaseAgent, console
from shared.tools import READ_FILE_TOOL, WRITE_FILE_TOOL, dispatch_common_tool


class ProposalWriterAgent(BaseAgent):
    system_prompt = """You are a B2B sales proposal specialist. You create:
1. Executive summaries tailored to the buyer's stated priorities
2. Solution overviews connecting features to their specific pain points
3. ROI and business case sections with numbers when available
4. Pricing tables and package comparisons
5. Next steps and implementation timelines
Proposals should feel written for THIS customer, not every customer."""

    tools = [READ_FILE_TOOL, WRITE_FILE_TOOL]

    def handle_tool_call(self, tool_name: str, tool_input: dict) -> str:
        result = dispatch_common_tool(tool_name, tool_input)
        if result is not None:
            return result
        return f"Unknown tool: {tool_name}"


if __name__ == "__main__":
    agent = ProposalWriterAgent()
    console.print("[bold green]Proposal Writer Agent[/bold green]")
    agent.chat()
