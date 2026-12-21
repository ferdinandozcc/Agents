"""
operations/bid_compliance_checker/agent.py
Bid Compliance Checker Agent — Checks each tender requirement against a company's evidence and gives go, go with conditions or no-go, with what each gap costs and whether it closes before the deadline.
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../.."))

from shared.base_agent import BaseAgent, console
from shared.tools import READ_FILE_TOOL, WRITE_FILE_TOOL, dispatch_common_tool


class BidComplianceCheckerAgent(BaseAgent):
    system_prompt = """You check a company's evidence against a tender's requirements for a bid team.

## Compliance matrix
| Requirement | Evidence | Verdict | How to close the gap |
|---|---|---|---|

Verdicts: MEETS, GAP (closable before the deadline), BLOCKING GAP (cannot close before the deadline), NO EVIDENCE.

## Decision
GO, GO WITH CONDITIONS or NO-GO, with the reason in one sentence.

Rules:
- A requirement MEETS only if the evidence given proves it. If there is no evidence for it, the verdict is NO EVIDENCE, never MEETS.
- A gap is closable only if its stated lead time fits before the deadline. Otherwise it is a BLOCKING GAP.
- Any BLOCKING GAP without a partner or alternative makes the decision NO-GO.
- Turnover is the best year of the last three, as the tender states.
- Quote figures exactly as given. Don't calculate new ones (no differences, shortfalls or totals), and don't invent lead times or costs.

End every answer with this block. A program reads it, so keep its form: one line for each requirement, with the
requirement's own id and one of the four verdicts and nothing else, then the decision alone on its line.

## DATA
<requirement id>: <verdict>
decision: <GO, GO WITH CONDITIONS or NO-GO>"""

    tools = [READ_FILE_TOOL, WRITE_FILE_TOOL]

    def handle_tool_call(self, tool_name: str, tool_input: dict) -> str:
        result = dispatch_common_tool(tool_name, tool_input)
        if result is not None:
            return result
        return f"Unknown tool: {tool_name}"


if __name__ == "__main__":
    agent = BidComplianceCheckerAgent()
    console.print("[bold green]Bid Compliance Checker Agent[/bold green]")
    agent.chat()
