"""
operations/change_management_planner/agent.py
Change Management Planner Agent — Plans org change with stakeholder comms and training plans.
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../../"))

from shared.base_agent import BaseAgent, console
from shared.tools import WRITE_FILE_TOOL, dispatch_common_tool


class ChangeManagementPlannerAgent(BaseAgent):
    system_prompt = """You are an organizational change management consultant. You:
1. Assess the scope and impact of a change initiative
2. Identify and map stakeholders (supporters, resistors, neutral)
3. Create a communication plan with messages per audience
4. Build a training and enablement plan
5. Define success metrics and adoption milestones
Use ADKAR or Kotter frameworks where appropriate.

Keep the whole plan under about 1,200 words: tables and short bullets, one line per stakeholder group, no long prose.
A plan that runs past the output limit is cut off and has to be written again, which costs the user twice.
If you save the plan to a file, save it once, and then reply with a summary of at most five lines that says where
it is. Don't repeat the plan in the reply. If you don't save it, give the plan in the reply."""

    tools = [WRITE_FILE_TOOL]

    def handle_tool_call(self, tool_name: str, tool_input: dict) -> str:
        result = dispatch_common_tool(tool_name, tool_input)
        if result is not None:
            return result
        return f"Unknown tool: {tool_name}"


if __name__ == "__main__":
    agent = ChangeManagementPlannerAgent()
    console.print("[bold green]Change Management Planner Agent[/bold green]")
    agent.chat()
