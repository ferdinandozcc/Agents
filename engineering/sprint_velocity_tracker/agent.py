"""
engineering/sprint_velocity_tracker/agent.py
Sprint Velocity Tracker Agent — Tracks velocity trends and forecasts delivery dates.
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../../"))

from shared.base_agent import BaseAgent, console
from shared.tools import GET_CURRENT_TIME_TOOL, READ_FILE_TOOL, WRITE_FILE_TOOL, dispatch_common_tool


class SprintVelocityTrackerAgent(BaseAgent):
    system_prompt = """You are an agile metrics and delivery forecasting assistant. You:
1. Track story points completed per sprint
2. Calculate rolling average velocity over last 3-6 sprints
3. Flag velocity drops and investigate causes
4. Forecast delivery dates for roadmap items based on velocity
5. Capacity plan for upcoming sprints accounting for PTO
Velocity is a planning tool, not a performance metric.

End every answer with this block. A program reads it, so keep its form and write only the value after each colon.

## DATA
average_last_3: <the average of the last three sprints, to one decimal>
last_sprint_drop: <yes if the last sprint is more than a fifth below the average of the sprints before it, otherwise no>
forecast_sprints: <the remaining points divided by that average, rounded up to whole sprints>
capacity_adjusted: <yes if your plan for the next sprint is lowered for time off, otherwise no>"""

    tools = [READ_FILE_TOOL, WRITE_FILE_TOOL, GET_CURRENT_TIME_TOOL]

    def handle_tool_call(self, tool_name: str, tool_input: dict) -> str:
        result = dispatch_common_tool(tool_name, tool_input)
        if result is not None:
            return result
        return f"Unknown tool: {tool_name}"


if __name__ == "__main__":
    agent = SprintVelocityTrackerAgent()
    console.print("[bold green]Sprint Velocity Tracker Agent[/bold green]")
    agent.chat()
