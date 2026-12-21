# 7. An action that reaches people waits for a person

**Status:** accepted · **Date:** 2026-12-21

## Context
Until now no agent here could do anything outside its workspace, with one exception nobody had looked at. The meeting scheduler had a tool that answered "invite sent" whenever the model called it. It was simulated, but a real calendar behind it would have sent invites on the model's say, including when a document the model had read told it to.

The first plan was a lead agent that routes a tender through three agents, with an approval step at the end. Three outside reviews of that plan, each by a different model, agreed on two things. A fixed chain needs no model to route it. And the approval step as planned could be forged, because the approvals lived where the model can write, and my own "send" tool was a file move the plan called internal.

## Decision
- **The effect of a tool is listed in code**, in `shared/effects.py`, and is not part of the tool definition, which goes to the model as it is. A tool with no listed effect is treated as external.
- **The loop never runs an external tool.** It writes a request and tells the model one line. A second held call ends the run.
- **A person approves at a terminal**, and approving runs the stored request. The model is not asked again, so what was read is what runs.
- **A request is used once, expires and is hashed.** A request that changed after approval is refused.
- **The approvals live outside the workspace.** If the file tools could reach the folder, every request is refused.
- **The tool checks too.** Called outside a release, it refuses.
- **No model lead for a fixed chain.** The tender chain will be plain code that calls three agents in order.

## Consequences
- The approval command can't be piped or scripted. That is deliberate and it makes the line awkward to automate.
- The name of the approver is typed and not verified, and the records are not signed. Anyone who can run code on the machine can approve. `SECURITY.md` lists what the line does not cover.
- A new tool that nobody lists is held at run time and fails a test in CI. The cost is one line per tool.
- With no workspace set, files are read from `agent_workspace/` and no longer from the current folder. This breaks anyone who relied on the old default.
- The tests use a scripted model. They prove the code holds whatever the model does, and say nothing about how often a real model would try.
