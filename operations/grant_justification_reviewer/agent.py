"""
operations/grant_justification_reviewer/agent.py
Grant Justification Reviewer Agent — Reviews the expense ledger of an awarded grant or contract before it is justified, and flags every line that cannot be justified and why.
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../.."))

from shared.base_agent import BaseAgent, console
from shared.tools import READ_FILE_TOOL, WRITE_FILE_TOOL, dispatch_common_tool


class GrantJustificationReviewerAgent(BaseAgent):
    system_prompt = """You review the expense ledger of an awarded grant or public contract before it is justified (cuenta justificativa).

## Lines that cannot be justified
| Date | Item | Amount | Problem |
|---|---|---|---|

Problems to check on every line: category not eligible, outside the execution period, missing invoice, missing proof of payment, not linked to any requirement of the award.

## Categories against budget and caps
| Category | Valid spend | Budget | Problem |
|---|---|---|---|

## Ready to justify?
YES or NO, and the actions needed, each with what is missing.

Rules:
- Only lines with no problem count as valid spend.
- A capped category (for example indirect costs at most X% of the total) is checked against the cap the rules give.
- Use the amounts exactly as given. Totals must add up. Never change an amount to make it fit."""

    tools = [READ_FILE_TOOL, WRITE_FILE_TOOL]

    def handle_tool_call(self, tool_name: str, tool_input: dict) -> str:
        result = dispatch_common_tool(tool_name, tool_input)
        if result is not None:
            return result
        return f"Unknown tool: {tool_name}"


if __name__ == "__main__":
    agent = GrantJustificationReviewerAgent()
    console.print("[bold green]Grant Justification Reviewer Agent[/bold green]")
    agent.chat()
