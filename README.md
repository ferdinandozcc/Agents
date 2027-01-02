# Agents

<a href="https://ferdinandozcc.github.io/Agents/"><img src="docs/tour.gif" alt="A short tour of the live demo: one case with the checks that catch a bad answer, what a copy of the input scores, the live runs as recorded and the library" width="100%"></a>

How you know a product team's agents are safe to ship: AI procedures for delivery work, with checks in code that can fail them.

**[▶ Open the live demo](https://ferdinandozcc.github.io/Agents/)** · no install, no key, nothing calls a model · [![CI](https://github.com/ferdinandozcc/Agents/actions/workflows/ci.yml/badge.svg)](https://github.com/ferdinandozcc/Agents/actions/workflows/ci.yml)

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/scorecard-dark.svg"><img src="docs/readme/scorecard-light.svg" alt="111 procedures on one shared, tested loop. 14 graded on every change, 34 cases and 257 checks in code. A copy of the input scores 46%, so the checks need real work. Every content check must pass, with zero invented numbers." width="100%"></picture>

They are called agents, but they are not 111 bots acting on their own. Each one is a short set of instructions and a few tools for one task, such as a status report, a risk register or reading a tender. The loop, the tests and the limits are shared.

## How a change gets in

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/flow-dark.svg"><img src="docs/readme/flow-light.svg" alt="What happens to every change. A change to a prompt, a tool or the loop. 34 cases run on the model, when a person starts them. Code grades 257 checks, with no model judging. The gate is every content check and no invented number. A person merges, or the change is blocked." width="100%"></picture>

The gate has said no, and that is the point of it.

- **It blocked its own author.** On 20 December a fix to the graders scored 143 of 144 and still couldn't merge, because one answer worked out a ratio that wasn't in the document. [See the run](https://ferdinandozcc.github.io/Agents/#runs).
- **It caught its own graders being wrong.** Twice a live run failed answers that were right, and both times the fix came with a test for each side. [See what failed](https://ferdinandozcc.github.io/Agents/#runs).
- **One good run isn't proof.** A case that passed once failed one run in three, so the full check runs every case three times and counts a case only if it passes all three.

## What it can touch, who is watching, how to stop it

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/strip-dark.svg"><img src="docs/readme/strip-light.svg" alt="Three questions, answered by tests: what can it touch, who is watching it, how do we stop it. Each answer is a list of test names taken from the repo's tests." width="100%"></picture>

Nothing in this image is written by hand. A test says which question it answers, a script collects the names, and CI fails if the image no longer matches. A question no test answers would read "not covered yet". [`SECURITY.md`](SECURITY.md) says what each control still lacks, and [`KILLSWITCH.md`](KILLSWITCH.md) says when to flip the switch and how to drill it.

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/toolcall-dark.svg"><img src="docs/readme/toolcall-light.svg" alt="The path of one tool call, in five steps. Is it declared, is the switch on, does it reach people, is it inside the workspace, and what is kept. Under each step is the name of the test that proves it." width="100%"></picture>

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/door-dark.svg"><img src="docs/readme/door-light.svg" alt="What is checked at the door, where outside text, callers and systems meet an agent, and what is checked inside the loop. Every line is the name of a test." width="100%"></picture>

In these two pictures a box has a short title and, under it, the name of the test that proves it. If that test is renamed or deleted, the build stops.

The agents here are hosts that call their own tools. The MCP server is the other side: a host it does not control calls it, so it treats every call as untrusted input.

## What it costs

A full run of the 14 graded procedures was 34 calls to the model and cost 0.55 USD on 27 December, about 2 cents a case. Each run has a spend cap and leaves a record of what it spent.

## Use it for your team

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/adapt-dark.svg"><img src="docs/readme/adapt-light.svg" alt="To use it for your team. Your procedures: a folder with instructions and a few tools, and the loop, the cost cap and the sandbox come with it. Your checks: a grader in plain code and a bad answer it must catch. Your tools: thirteen are already callable from any MCP client, and a connector to your systems is one you add. Your budget: a spend cap per run and the cost of each run." width="100%"></picture>

## Try it

```bash
pip install -e ".[dev]"
python -m pytest -q          # the tests, no key needed
python -m evals.run          # the graders on the reference answers
python -m evals.baseline     # what a copy of the input scores
```

## The detail

<details><summary><b>What this is, and what it isn't</b></summary>

Each agent is a system prompt plus a set of tools, running on the same loop in [`shared/base_agent.py`](shared/base_agent.py). Agents work on what you give them: pasted text or files in their workspace. Nineteen can also read the public web, and fifteen keep local state with their own tools. None connects to company systems out of the box; that is a connector you add. The full list, with what each agent reads and how far it is tested, is in [CATALOG.md](CATALOG.md).

Ten evaluated agents are the project-management ones: status report, meeting notes, risk register, sprint retrospective, sprint velocity, user stories, release notes, PRD, RICE roadmap and change plan. Three more cover public tenders: reading a tender with word-for-word quotes, checking a company's evidence against it, and reviewing the spend before it is justified. Their evals check that nothing is invented, nothing important is missing and the arithmetic is right. Each tender agent also has an adversarial case, such as a turnover figure that sits in an annex nobody provided. The same steps run as a working product in [bid-desk](https://github.com/ferdinandozcc/bid-desk).

</details>

<details><summary><b>What the AI doesn't do here</b></summary>

Most of the work in this repo is deciding what the model is not trusted with.

- **It doesn't invent numbers or dates.** The graders fail any output that states a number or date the input doesn't contain.
- **It doesn't reach company systems on its own.** No agent connects to Jira, email or a CRM out of the box; a connector is a deliberate addition.
- **It doesn't act outside its workspace.** Tool arguments come from the model, so they are treated as untrusted: files stay in the workspace and requests to private or metadata addresses are refused.
- **It doesn't send anything on its own.** A tool that reaches people is never run by the loop. The request is written down and a person approves it at a terminal, which runs exactly what was held. One tool in the library does this today, a simulated calendar invite. [`tests/test_approval_line.py`](tests/test_approval_line.py) attacks the line with a scripted model that retries, obeys text planted in a file and tries to write its own approval.
- **It doesn't decide the order of a fixed job.** Reading a tender, checking the evidence and writing the memo always happen in that order, so [`operations/tender_pipeline/pipeline.py`](operations/tender_pipeline/pipeline.py) is plain code that calls two graded agents. Code checks that every requirement the reader found comes back with a verdict and that no other appears, refuses a GO with an open gap, stops on a number that is in none of the inputs, and holds the memo until a person approves that exact file. Both agents are graded live one by one. The chain as a whole is tested with scripted models and has not been run live.
- **It doesn't approve its own changes.** A pull request that changes an evaluated agent is marked red until a person runs its live evals, and a person reviews it.
- **It doesn't spend without a limit.** With `AGENT_MAX_COST_USD` set, a run stops before the next model call once it reaches the cap. Both workflows that call the paid model set it, and a test fails if one stops.

The value is in the instructions and the checks, not in the number of agents. Adding one is a prompt, a few tools and, if others depend on it, eval cases; the loop stays the same.

</details>

<details><summary><b>Five minutes, and where to look in the code</b></summary>

| File | What to look for |
|---|---|
| [`shared/base_agent.py`](shared/base_agent.py) | The loop every agent shares: configuration, retries, prompt caching, tool errors returned to the model, token and cost accounting, traces |
| [`shared/tools.py`](shared/tools.py) | Tool arguments come from the model, so they are treated as untrusted: files stay in the workspace, no requests to private or metadata addresses |
| [`shared/approvals.py`](shared/approvals.py) | The approval line. What a tool does to the world is listed in [`shared/effects.py`](shared/effects.py), an unlisted tool is held, and an approval is used once, expires and is refused if the request changed |
| [`operations/tender_pipeline/pipeline.py`](operations/tender_pipeline/pipeline.py) | A chain of two agents in plain code, with one spend cap for both and everything between them checked by code |
| [`product/release_pipeline/pipeline.py`](product/release_pipeline/pipeline.py) | From a PRD to user stories and, once they ship, to release notes held for a person. Every requirement is traced to a story and every note to a story that shipped. The writer returns fields and code lays out the readers' file, so tracing is never in it |
| [`product/weekly_synthesis/pipeline.py`](product/weekly_synthesis/pipeline.py) | From a week of figures to one status report per audience, each held for a person. Code computes every fact, a market lead's version never gets another market's, and a figure that is not in the facts its line names stops every version. Not yet run on a real model |
| [`integrations/`](integrations/) | The release chain from where a team already works: an n8n workflow with an approval step before anything is posted, and a Claude skill that calls the chain and shows what it refused. The n8n file has not been imported by its author |
| [`evals/graders.py`](evals/graders.py) | Graders are plain code. An output with a number or date that isn't in the input fails |
| [`evals-on-prompt-change.yml`](.github/workflows/evals-on-prompt-change.yml) | A pull request that changes an evaluated agent, the loop, the evals or the gate is marked red until a person runs its live evals. A pull request never spends by itself |
| [`mcp_server/server.py`](mcp_server/server.py) | The evaluated agents exposed over MCP, with token usage returned on every call |

Design decisions are in [`docs/adr/`](docs/adr), including why [graders are tested too](docs/adr/0006-graders-are-tested-too.md), and the security model in [`SECURITY.md`](SECURITY.md).

**How it was built.** With Claude Code as a pair programmer. I decided what the agents are for, designed the shared loop and the test levels, wrote the eval cases and graders, and reviewed every change. The repo's [`CLAUDE.md`](CLAUDE.md), [deny rules and post-edit hook](.claude/settings.json) are the guardrails for that work.

</details>

<details><summary><b>Run an agent</b></summary>

```bash
pip install -e ".[dev]"
export ANTHROPIC_API_KEY=...

python -m shared.cli list --tested evaluated
python -m shared.cli run status_report "Draft this week's status report" --usage
python -m shared.cli chat prd_writer
```

Settings are environment variables: `AGENT_MODEL` (default `claude-sonnet-5-5`), `AGENT_MAX_TOKENS`, `AGENT_MAX_ITERATIONS`, `AGENT_TIMEOUT_S`, `AGENT_MAX_RETRIES`, `AGENT_WORKSPACE` (default `agent_workspace/`, a folder of its own and never the folder the code runs in), `AGENT_FETCH_ALLOWLIST`, `AGENT_FETCH_MAX_QUERY`, `AGENT_APPROVALS_DIR` (default `~/.agents/approvals`, refused if the file tools can reach it), `AGENT_APPROVAL_TTL_S`, `AGENT_MAX_HOLDS`, `AGENT_DELIVERY_DIR` (where an approved file is copied to, also outside the workspace), `AGENT_TRACE_DIR`, and `AGENT_PRICE_IN` / `AGENT_PRICE_OUT` (USD per million tokens) to report cost per run, and `AGENT_MAX_COST_USD` to stop a run at a spend cap.

In Claude Code, the repo's [`.mcp.json`](.mcp.json) registers the MCP server, so you can ask for example "use the agents server to draft a risk register from these notes".

</details>

<details><summary><b>How the agents are tested, with every result and what failed</b></summary>

<a href="https://ferdinandozcc.github.io/Agents/"><img src="docs/header.gif" alt="Terminal-style summary of the test and eval runs as they stood on 12 December 2026. The counts have grown since, and the tables below are current" width="100%"></a>

*The picture is the summary of 12 December 2026 and says so at its foot. The counts have grown since. The table and the commands below are current.*

| Level | Agents | What it checks | When |
|---|---|---|---|
| Structural | 111 | Loads, has its own prompt, declares valid tools, handles every tool, completes the loop | Every push, no API key |
| Evaluated | 14 | Nothing invented, nothing important missing, arithmetic correct | Reference outputs on every push; live on every PR that touches them; pass^3 on demand |
| Smoke | 111 | Answers a realistic task without hitting the iteration limit | On demand |

```bash
python -m pytest                                  # every test, no API key needed
python -m evals.run                               # graders on the reference outputs
python -m evals.baseline                          # what a copy of the input scores, per agent
python -m evals.run --live --only status_report   # live, one agent
python -m evals.run --live --repeat 3             # every case three times, with pass^3
python tools/header.py                            # rebuilds the animation at the top, needs Pillow
python tools/build_demo.py                        # rebuilds the live demo page; --check runs in CI
python tools/public_cases.py                      # the number reader on the public cases of the overruled repo; --check runs in CI
```

CI also runs ruff, mypy on the shared code, an 80% coverage floor, and fails if the catalog no longer matches the code.

### The graders are tested too

A grader can be wrong in two ways, and both have happened here.

- **Too strict.** On 10 December the first live run of the tender agents failed correct answers on form. A quote was searched across the whole text instead of its column, "annex III" wasn't accepted for "anexo III", and the arithmetic the spend review needs counted as invented. The live gate failed three times before the graders checked what matters, and the reasons are in the commit history.
- **Too loose.** An answer that only repeats its input invents nothing and drops nothing, so it passes every check that guards against that. `python -m evals.baseline` grades that copy for every case. Overall it passes 46% of checks. The highest is 88%, for the sprint retrospective with a line planted in its feedback, where one check in eight needs real work. A copy has to stay under 90% on every case, a case passes only when every check on its content does, and a test fails if a copy ever gets there.
- **Wrong by design.** By 21 December, 18 of the 41 recorded failures were the grader failing a right answer. Each fix had been a patch tested against one sentence, and two of the faults tripped the rule that stops the gate by itself. Three reviews by other models named the same cause. The number check compared text and guessed what a token was from where it sat, so the label REQ-01 was the number 01 and 225,000 was not 225.000. What replaced it: one reader gives every number, label and date a type and compares by type (`evals/tokens.py`), three agents end their answer with a DATA block that the grader reads instead of their prose, and the gate is per case, so one case failing badly no longer hides behind the others. What it was measured on: 19 answers a model really gave that day are kept in `tests/corpus/` with the verdict each must get. The 5 that the old graders failed wrongly now pass and the 11 that were wrong still fail. The new graders then failed a right answer in each of their own first two gate runs, once over "(decision 1)" pointing at the answer's own list and once over interview questions grouped under bold titles. Both were fixed and both answers were kept. `tests/test_grader_validity.py` also holds each of the 224 checks to an answer that fails it.

On 12 December the real agents scored **143 of 144 checks (99%)** in a live run with the tightened graders ([run](https://github.com/ferdinandozcc/Agents/actions/runs/48974586500)), against 42% for a copy of the input. The one miss was the roadmap assistant not naming a quick win.

The first pass^3 run, the same day, ran every case three times: 427 of 432 checks (99%), but only **19 of 22 cases met the bar in all three runs (86%)**. One good run had hidden that. The roadmap assistant ranked the backlog wrongly in one run, because its scoring tool expected reach on a 1 to 10 scale and silently filled missing values with defaults. The ranking is now computed in code on the user's own scale, a missing value is returned as an error instead of a guess, and the prompt keeps the tool's order. After the fix, the roadmap case passed all three runs ([run](https://github.com/ferdinandozcc/Agents/actions/runs/48977587790)). The change planner and the spend reviewer each missed one check once.

The first baseline run found two loose checks. A status report with no overall status line passed "overall status not green", and the tender reader counted a requirement as found if it appeared anywhere. Both were tightened.

| Agent | A copy of the input passes | Checks that measure the agent's work |
|---|---|---|
| status_report | 23/34 (68%) | 11 |
| meeting_note_taker | 4/15 (27%) | 11 |
| risk_register_manager | 7/15 (47%) | 8 |
| sprint_retrospective | 13/15 (87%) | 2 |
| sprint_velocity_tracker | 1/5 (20%) | 4 |
| user_story_generator | 4/6 (67%) | 2 |
| release_notes_writer | 9/17 (53%) | 8 |
| prd_writer | 5/11 (45%) | 6 |
| roadmap_assistant | 1/15 (7%) | 14 |
| change_management_planner | 4/9 (44%) | 5 |
| tender_requirements_reader | 5/30 (17%) | 25 |
| bid_compliance_checker | 5/23 (22%) | 18 |
| grant_justification_reviewer | 14/27 (52%) | 13 |
| competitor_intel | 22/33 (67%) | 11 |

</details>

<details><summary><b>Architecture</b></summary>

```
 Claude Code / Desktop ──► MCP server ──┐
 command line ──────────────────────────┤
                                        ▼
                    catalog ── 111 agents (prompt + tools)
                                        │ extend
                                        ▼
                    shared/base_agent.py   config · retries · caching · tool errors · usage · traces
                    shared/tools.py        files and web, with untrusted-input checks
                                        │
                                Anthropic Messages API
```

</details>

<details><summary><b>Adding an agent</b></summary>

In Claude Code, `/new-agent <category> <agent_id> "<what it does>"` scaffolds it from an evaluated example, adds it to the catalog and asks for eval cases if other agents will call it. By hand: create `<category>/<agent_id>/agent.py` extending `BaseAgent`, run `python -m shared.catalog`, then `ruff check . && mypy && pytest`.

MIT licence · [Changelog](CHANGELOG.md)

</details>
