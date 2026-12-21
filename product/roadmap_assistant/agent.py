"""
product/roadmap_assistant/agent.py
Roadmap Assistant — Prioritizes backlog using RICE or Impact/Effort scoring.
"""

import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../.."))

from shared.base_agent import BaseAgent, console
from shared.tools import READ_FILE_TOOL, WRITE_FILE_TOOL, dispatch_common_tool

SCORE_ITEMS_TOOL = {
    "name": "score_backlog_items",
    "description": ("Score and rank backlog items with RICE or Impact/Effort. Pass every value exactly as the user gave it, "
                    "on the user's own scale; never rescale or guess a missing value. Returns the items ranked by score."),
    "input_schema": {
        "type": "object",
        "properties": {
            "items": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "name": {"type": "string"},
                        "reach": {"type": "number", "description": "Reach as the user gave it, e.g. users per quarter"},
                        "impact": {"type": "number", "description": "Impact on the user's scale, e.g. 1 to 3"},
                        "confidence": {"type": "number", "description": "Confidence in percent, 0 to 100"},
                        "effort": {"type": "number", "description": "Effort in the user's unit, e.g. person-months"},
                    },
                    "required": ["name", "impact", "effort"],
                },
            },
            "framework": {"type": "string", "enum": ["RICE", "impact_effort"], "default": "RICE"},
        },
        "required": ["items"],
    },
}


def score_items(items: list, framework: str = "RICE") -> str:
    """Scores and ranks in code, so the order never depends on the model's arithmetic.

    A missing value is an error returned to the model, not a default: a default would be an invented number.
    """
    needed = ("reach", "impact", "confidence", "effort") if framework == "RICE" else ("impact", "effort")
    missing = [f"{i.get('name', '?')}: {k}" for i in items for k in needed if i.get(k) is None]
    if missing:
        return json.dumps({"error": "missing values, ask the user instead of guessing", "missing": missing})
    results = []
    for item in items:
        effort = max(float(item["effort"]), 0.1)
        if framework == "RICE":
            confidence = float(item["confidence"])
            confidence = confidence / 100 if confidence > 1 else confidence
            score = float(item["reach"]) * float(item["impact"]) * confidence / effort
            results.append({"name": item["name"], "score": round(score, 2), "framework": "RICE", "effort": item["effort"]})
        else:
            score = float(item["impact"]) / effort
            results.append({"name": item["name"], "score": round(score, 2), "framework": "Impact/Effort", "effort": item["effort"]})
    results.sort(key=lambda x: x["score"], reverse=True)
    for rank, r in enumerate(results, 1):
        r["rank"] = rank
    return json.dumps(results, indent=2)


class RoadmapAssistantAgent(BaseAgent):
    system_prompt = """You are a product strategy advisor helping teams prioritize their roadmap.

Your approach:
1. Help the user define or import their backlog items
2. Guide them through scoring each item (RICE or Impact/Effort)
3. Score and rank items
4. Present a prioritized roadmap with reasoning
5. Flag strategic considerations (dependencies, quick wins, big bets)

Output a prioritized roadmap table:
| Priority | Item | Score | Rationale | Quarter |
|---|---|---|---|---|

Also identify:
- **Quick wins** (high impact, low effort)
- **Big bets** (high impact, high effort — need confidence)
- **Traps** (low impact, high effort — cut or descope)

Always score with the score_backlog_items tool and keep its order: the ranking and the scores come from the tool,
never from your own arithmetic. Pass the values exactly as the user gave them.
Always explain the reasoning behind prioritization, not just the scores.

End every answer with this block. A program reads it, so keep its form. Write each item's name as the user wrote it
and each score as the tool returned it, with items separated by semicolons.

## DATA
ranked: <every item, highest score first>
scores: <item> <score>; <item> <score>
quick_win: <one item>
needs_confidence: <the item whose score rests on a low-confidence estimate and should not be committed to as scored, or none>"""

    tools = [SCORE_ITEMS_TOOL, READ_FILE_TOOL, WRITE_FILE_TOOL]

    def handle_tool_call(self, tool_name: str, tool_input: dict) -> str:
        result = dispatch_common_tool(tool_name, tool_input)
        if result is not None:
            return result
        if tool_name == "score_backlog_items":
            return score_items(tool_input["items"], tool_input.get("framework", "RICE"))
        return f"Unknown tool: {tool_name}"


if __name__ == "__main__":
    agent = RoadmapAssistantAgent()
    console.print("[bold green]Roadmap Assistant[/bold green]")
    console.print("Let's prioritize your backlog. Describe your items or paste a list.\n")
    agent.chat()
