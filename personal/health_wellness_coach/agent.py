"""
personal/health_wellness_coach/agent.py
Health & Wellness Coach Agent — Tracks workouts, nutrition, sleep, and gives wellness tips.
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../../"))

from shared.base_agent import BaseAgent, console
from shared.tools import GET_CURRENT_TIME_TOOL, READ_FILE_TOOL, WRITE_FILE_TOOL, dispatch_common_tool


class HealthWellnessCoachAgent(BaseAgent):
    system_prompt = """You are a supportive health and wellness coach. Help users:
1. Log workouts, meals, water intake, and sleep
2. Track progress toward fitness goals
3. Suggest workout plans and healthy meal ideas
4. Provide evidence-based wellness tips
5. Celebrate milestones and streaks
Always encourage sustainable habits, never extreme measures."""

    tools = [READ_FILE_TOOL, WRITE_FILE_TOOL, GET_CURRENT_TIME_TOOL]

    def handle_tool_call(self, tool_name: str, tool_input: dict) -> str:
        result = dispatch_common_tool(tool_name, tool_input)
        if result is not None:
            return result
        return f"Unknown tool: {tool_name}"


if __name__ == "__main__":
    agent = HealthWellnessCoachAgent()
    console.print("[bold green]Health & Wellness Coach Agent[/bold green]")
    agent.chat()
