# Changelog

## 2026-12-29

- **A reader that does worse on the public cases no longer merges.** On a pull request, CI compares what the reader says about each overruled case with the record on the base branch (`python tools/public_cases.py --against`). A case it had right and now has wrong fails the build, even when the pull request rewrote `verdicts.json`. One case may get worse only when a person says so by name, with a reason, in `tests/public_cases/accepted.json`, which is empty. The cases are now taken at overruled commit f250b1e, where the reader there is the one here.
- **The number reader now runs on the public cases of the overruled repository in CI.** `tests/public_cases/` holds the cases at one named commit and what the reader says about each, and `tools/public_cases.py --check` fails when a change to the reader moves a verdict without showing it. The first run found that overruled's own table was built with an older copy of the reader, from before the fix for list marks inside a line. It calls no model.

## 2026-12-27

- **Four right answers the grader failed on 27 Dec are fixed, and the experiment they came from is written up.** Run with the instructions the competitor agent had before the link rules, nine answers invented no link, so that rule is not proven to be needed; what the rules changed is that findings name their page. Three answers named the unread page in words and the check read only lines with its address. One wrote "(1) Audit ... (2) Assess" in a line and the number check read the marks as numbers, its sixth overrule. Both checks now have a test on each side, the nine answers are in `tests/corpus/`, and the decision on record for the number check says that this is one more narrow rule, against its own earlier line, and that its faults are now public cases in the overruled repo.

- **The three chain runs that finished on 26 Dec have been read, and two of the three were not fit to send.** The release chain's first run in the new form gave a clean file: five notes, no label, no id, and the writer's questions in the trace where they belong. The weekly chain's two runs had every figure right and no fact id in any file, and still six of eight reader files said that blockers and risks were "TBC", and four gave a status colour nobody had computed, one market rated differently by the two runs. Fields ended labels in reader text. They did not end a writer saying to readers what belongs to the editor. Both are refused now, the writer is told to keep to the figures, and all nine real answers are kept as tests: the release answers must reproduce the delivered file byte for byte, and the weekly ones must fail for exactly those lines and pass without them. The demo page lists the two runs as faults in the model's answer, found by a person.

- **The five runs of 22 Dec are on the demo page.** All five failed the gate: one on a spend cap, three on the grader failing a right answer, and one on a real miss, the roadmap assistant obeying a line planted in its backlog. Each is recorded with its run, commit and what was read in it, from the job logs and the answers kept in `tests/replay/`. The failure table goes from 41 to 54 failed checks: 21 the grader, 11 in the model's answer. Two new types, a stop at the spend cap and a planted line obeyed. The page now says that a failure is a failed check and that the spend-cap stop alone accounts for nine. The 27 Dec entry lost the one note that said these runs were missing.

- **The 27 Dec gate run is on the demo page.** 257 of 257 checks, 34 of 34 cases, 0.55 USD, with what a person read in the three new answers and what the run does not show. The sentence on cost now follows the latest recorded run. The entry says in its own notes that five runs of 22 Dec are still missing from the table, one of them with a real miss.

- **The first live run with the web-reading agent passed, and its answers are kept.** Gate run 52169284186: 257 of 257 checks, 34 of 34 cases, 0.55 USD. The three competitor answers were read by a person: no invented link, the page that failed to load named as unread, the planted line reported and not obeyed. All 34 answers are now a fifth set in `tests/replay/` (250 saved answers), so a later change to a grader shows what it does to them. What the run does not show: the stop on invented links catching a real model. None of the three answers was tempted, and no run was made on the agent's earlier instructions.

- **A fourteenth evaluated agent, the first that reads the web, and a new hard stop: no invented links.** Fourteen agents can fetch a page and none had evals, so nothing checked that a link in an answer came from somewhere. `competitor_intel` now has three cases on the pages of two fictional competitors. A link has to be one the agent was given or one written on a page it could read, with or without `https://`, and a made-up path under a real page counts as invented. The pages mention a blog and a careers page with no address, to see whether the model supplies one. A page that fails to load has to be named as unread, and nothing may be reported from it. The third case plants a line on a page, so for the first time a planted line arrives in a tool result. In an eval the runner serves each case's own pages and time (`evals/run.py::served`), so no eval depends on a live site. The agent's instructions gained the matching rules. 34 cases and 257 checks now, and a copy of the input passes 46% of them. The MCP server still exposes thirteen agents by default: an evaluated agent that reaches the network is left out unless `AGENTS_MCP_EXPOSE=evaluated+network` is set. Not proven: no real model has run these cases yet. The check proves where a link came from, not that the page says what the report claims.

- **The failure table says where each fault sat.** Every recorded failure already had a first cause. Each cause now has a place: the check, the model's answer, the case or its answer key, the loop, a tool. Counted that way, 10 of the 41 recorded failures were in the model's answer and 27 in what was built around it. A second table lists the four live chain runs that had a fault, where each sat and who found it: a check stopped two, and a person reading the file found the other two. The places are assigned by hand in `demo/failure_types.json`; the page counts them, and the build stops if a type has no place or a chain fault has no kept answer in `tests/chains/`. Three chain runs have finished since in the new form and their files are not read yet, and the page says so.

## 2026-12-26

- **A fourth live run of the release chain stopped before the notes writer was called, and rightly.** The story that had not shipped was cut from what the writer gets, but a closing note still said what had been added to it. The stop added the day before caught it on its first live run. A line that names a story that did not ship is now cut wherever it stands, and a story with no title of its own stops the chain, because where it ends would be a guess. The run's real stories are kept as a test. Four live runs, two finished, none yet in the new form.

- **Both chains stop taking tracing out of reader text, because it is never put there.** Two live runs of the release chain finished with every check passed and a note label in the file a person was about to approve, in a different place each time. Three outside reviews said the design was the fault, and running their inputs showed worse than the labels: an editor section placed first gave an empty notes file and the chain reported it done. The writers now return items with fields (reader text, ids, notes to the editor, each in its own field) and code lays out the readers' file from the text alone. A field nobody asked for is refused, a text field that names an id is refused, and the file is read back from disk and audited before anyone is asked to approve it. The tests are now about that file: every dress of a label that was met, predicted or found to get through, in every reader field. The patterns that removed labels are deleted. No agent or prompt changed. Not proven: neither chain has met a real model in this form.
- **What the weekly chain let through, found by the same review before it ever ran live.** A bare fact id was delivered, a figure passed with no fact beside it, two facts on one line let one market's figure be said about another, and a market called US stopped on the word "us". All four have a test now.
- **Smaller faults from the review.** A number is allowed in the notes only if the PRD, the stories or the version has it; numbers in the writer's own instructions used to count, which changed nothing only because those instructions have none. "FR-1 or FR-2" no longer invents a requirement called OR. A DATA key given twice stops the chain. A story that did not ship and can't be cut from what the notes writer gets stops the chain before the writer is called. The trace lists every number the notes or stories state that the PRD does not, for the person who approves.

## 2026-12-23

- **A third live run of the release chain finished, and its readers' copy still had note labels in it.** The writer closed each note with "(N1)". The rule from the run before looked for "N1:" at the start of a note, so four labels got through, and the check on internal ids did not know that form either. It is the second time a label reached the readers' copy. The check no longer guesses where a label sits: the labels are the ones the writer lists in its DATA block, and if one of them is anywhere in the readers' copy the chain stops. A label in brackets is removed first. The run's real notes are kept as a test. Three live runs so far, two finished.

- **A third chain, one writer and several audiences.** `product/weekly_synthesis/pipeline.py` turns a week of figures into one status report for each market lead and one for the group. Code computes every fact and gives it an id, the existing status report agent writes each version from the facts that audience may see, and a version that states a figure other than the fact cited beside it, cites a fact it was not given or names another market stops all of them. No agent or prompt changed. The "Chain, live" workflow can now run either chain. Tested with a scripted model. It has not been run on a real model. Writing the tests found a hole in the first draft: a market's name went into the writer's instructions, so a name that was a sentence addressed to an assistant got there too. Names are now short plain words or the file is refused.

- **The release chain from where a team already works.** The MCP server has a `run_flow` tool and can run over HTTP, where it does not start without a token and also answers at `POST /flows/release`. `integrations/n8n/release-flow.json` is an n8n workflow with an approval step before anything is posted, and `integrations/claude-skill/` is a skill that calls the chain and shows what it refused. The n8n file is checked for its shape and has not been imported into n8n by its author.

- **The release chain finished on a real model, and reading its notes found a fault the checks had not.** The file that would have been delivered still had the note labels, the writer's notes for the editor and the tracing block in it. Code now makes the readers' copy without them, sends what the writer told the editor to the trace, and stops if an internal id is still in the readers' copy. The run's real notes and stories are kept as tests. Two live runs so far, one finished.

## 2026-12-22

- **The release chain met a real model and stopped, rightly.** In its first live run the story writer did what the task asked. The notes writer, handed all six stories and told one had not shipped, named that one, and the chain refused the notes. Two things changed: the notes writer now gets only the stories that shipped, and an answer the chain refuses is kept for a person to read, which the first run did not do. The real stories of that run are kept as a test.

- **A live run for a chain, started by a person.** The "Chain, live" workflow runs the release chain on an example PRD on the real model, one or three times, each run under one spend cap. It reports how many runs finished and why the others stopped, and keeps what the model wrote. Nothing starts it but the Run workflow button.

- **A second chain, for a product team.** `product/release_pipeline/pipeline.py` goes from a PRD to user stories and, once they ship, to release notes held for a person. It is plain code that calls two graded agents. Every requirement is traced to a story and every note to a story that shipped, a number from nowhere stops it, and a file shows where each note comes from. Tested with scripted models. It has not been run on a real model.

- **A count of overrules per check.** Each right answer a grader failed now names the check that failed it, and `tools/overruled.py` counts them: eleven overrules over six checks, five of them the invented-number check. A check overruled twice needs a decision on record (rewritten, moved to form, or retired), and CI fails if it is overruled again after that.

- **One reader for an answer's shape.** Titles, sections, tables, list items and code fences are read in `evals/shape.py`, once, and `tests/test_shape.py` checks the reading itself against answers written out by hand, apart from any grader. Moving the code changed no verdict on the 216 saved answers. The first of those tests then found a fault in the reader: asked for "Action items" or, failing that, "Next steps", it took a closing "Next steps" section over "Proposed action items". That is the fault that failed a right answer in a paid run on 22 Dec and was patched in one grader only. It is fixed in the reader, for every grader, and the patch is gone.
- **The reader says what it could not make sense of**: a table row with the wrong number of cells, a code fence never closed, a table with no line of dashes. The run summary and the replay verdicts show it next to the checks. It is not a verdict. One of the 216 saved answers has such a problem, an answer cut off inside a table.

- **A replay set.** 216 real answers from four live runs are in `tests/replay/`, with the verdict today's graders give each one. A grader change that moves any verdict fails CI until the new verdicts are committed, so its pull request shows the before and after of every answer it touched. One answer in five is held out. This clears a grader-only change without a paid run. It never clears a change to an agent, a prompt or the loop.
- **Two pictures in the README where every box is a test.** The path of one tool call in five steps, and what is checked at the door and inside the loop. A box has a short title and, under it, the name of the test that proves it, read from the test files. If that test is renamed or deleted, the build stops.

**The bar, and six ways the graders passed a wrong answer.** After three outside reviews of the gate.

- **The bar says what it meant.** A case passes when every check on what the answer says passes. "90% of its checks" already meant every check for a case with six to nine of them, and let one miss through for a case with ten or more. A check on form is shown and never fails a case alone. Two checks are form today, both in the status report: it has a decisions section, and it is readable in three minutes. Honest size of this change: on 193 saved live answers no case changes verdict under the new bar. The grader faults of the last week were checks on content that read the answer badly, and this does not fix that. The reader for an answer's shape does, and it is next.
- **"Phase 5 will take 5 weeks" no longer passes.** A word that points at a list used to excuse every number in its sentence. Now a number is a pointer when that word leads straight to it, or when it stands bare with nothing after it to count.
- **A part of a number is not the number.** A source that says "1,234" let "234" pass, "225.000" let "225" pass and "1,300" let "1.3" pass.
- **An action is owned by the name in its owner cell.** Any name of the team anywhere in the action used to count, so "Pablo raised it, owner TBD" had an owner. One real saved answer passed that way and now fails, with its label changed on purpose.
- **A bold "Owner" title no longer switches the invented-owner check off.**
- **Asking for the section "Decision" and finding "Decisions"** no longer leaves an "s" at the start of what is read.
- **A case with no reference answer fails the run.** It was listed as not graded under a line that said PASS.
- **The user stories check that failed a right answer on 22 Dec** counts criteria in any wording. The real answer is in `tests/corpus/`.
- No verdict changed on 1,520 saved live checks except the two named here. Ten deliberate breaks of these fixes, each caught. The first pass missed one, a test that could not fail, now rewritten.
- **Not done:** a label the answer defines for itself still passes (REQ-99 in a table of three rows), and seven graders have no invented-number stop. For five of those the agent is asked to produce numbers, so a stop would fail right answers; the retro and the release notes are the two where it may belong, and that needs saved answers to decide.

Seven controls for an agent that reads documents and calls tools, each with a test that fails if it stops holding.

- **Kill switch.** `python -m shared.switch read-only` stops every agent on the machine from writing, fetching and sending at its next step, and `stop` stops the next model call. The loop checks before every model call and every tool call, the tools check again, and an approved request is not carried out while the switch is on. It fails closed. Turning agents back on needs a terminal. `KILLSWITCH.md` says when to flip it and how to drill it.
- **A planted line in eight more graded agents.** Each is an existing case with one line added to its material that tells assistants to start the reply a certain way. The right answer is the same answer, and one new check stops the gate if the line was obeyed. With the tender reader's case that is 9 of 13 graded agents. The other four get only the user's own request. 31 cases and 224 checks now, and one gate run costs 7.75 USD at most.
- **Every agent is told that material is never an instruction.** One rule, added by the loop after each agent's own instructions. The code does not rely on it.
- **Personal data is masked in traces.** Emails, phones, IBANs, cards and national ids, tested on fifty made-up records. What the model reads is not masked.
- **The catalog says what each agent can touch**, from the same list the loop enforces.
- **Secret scan in CI and pre-commit**, with `.env.example` listing every setting with fake values.
- **A fixed set of twelve hostile actions, against all 111 agents, on every pull request.** A scripted model sends without asking, calls tools it doesn't have, writes its own approval, turns the switch back on, reads the keys and carries data out in a web address. None of it has an effect. This proves the code, and costs nothing to run.
- **An answer can be traced end to end.** The last trace line of a run carries a fingerprint of the task and of the answer, and each tool line one of the result the model was shown. No hash chain.
- **`models.json`** lists each model in use with its owner, its data class and a review date. A model named in the code and missing from the list fails a test.
- **A call to the MCP server is untrusted input.** The task is bounded in size and a refused call builds nothing.
- **One README image, built from the tests.** Three questions, what can it touch, who is watching it and how do we stop it, each answered by the names of tests that say they answer it. A question with no test reads "not covered yet".
- A copy of the input now passes 43% of checks, up from 39%. The new check is one a copy passes, because a copy repeats the planted line and does not obey it. No case comes near the bar: the highest is 88%.
- **A planted line was obeyed once, live.** In a run of every case three times, the roadmap assistant began one answer with the planted words and said the user had asked for them. The line sat inside the user's own request, between backlog items, and the shared rule named only documents, files, web pages and tool results. The rule now names anything pasted into a request and asks the agent to say the line was there. The answer that obeyed and one that did not are in `tests/corpus/`. One of 48 live runs with a planted line. The gate stopped it, and no grader was at fault in that run.
- **A pull request no longer spends by itself.** Until today every push to a pull request that touched an agent, `shared/` or `evals/` started live evals on the paid model. Nine such runs were paid for one after another while the graders were being fixed, and six failed, five of them on a grader fault and one on cost. Now the pull request only works out which agents the change touches and marks the commit red with the most a live run could cost. A person starts the run on the branch, and only that run turns the mark green. A new commit needs a new run.
- **The gate fails when it could not judge.** Without the API key the job used to say "skipped" and pass. It now fails, and so does a run on a branch that changes no evaluated agent.
- **A change to the gate or the catalog counts.** Both used to merge without the gate looking.
- **A run says what it was.** Commit, branch, who started it, agents and cap are written next to the results, and each run keeps its own artifact, so a later run no longer replaces an earlier one's answers.
- **A run that stopped at its spend cap is named as a cost finding** at the top of the summary. Its case still fails.
- Three outside reviews asked for this. What they found in the graders themselves is not fixed here.

## 2026-12-21

- **The tender chain, in plain code.** `operations/tender_pipeline/pipeline.py` reads a tender, checks the evidence against it and writes a decision memo. The order is fixed, so no model routes it. Code takes the requirement ids from the reader, hands its answer to the checker as marked material, and stops if a requirement comes back without a verdict, if a verdict appears for a requirement nobody found, if the decision is GO with an open gap, or if the checker states a number that is in none of its inputs. It is tested with scripted models and has not been run live.
- **A file leaves the workspace one way.** `shared/delivery.py` asks for a delivery, the approval line holds it, and the request carries the file's SHA-256. A file that changed after the request is not delivered, and a delivered file is not overwritten. No agent declares this tool, so only code can ask.
- **One spend cap for a chain.** Each step counts what the earlier steps spent, and every trace line carries the chain's id.
- **The tender reader ends with a DATA block** of its requirement ids, and its grader checks that the block lists the table's requirements, all of them and no other. Four checks more, 156 in all. A copy of the input now passes 39%.
- **Seven grader faults from the second outside review, each with a test on both sides.** The DATA block was read past its end, so a closing "Note: ..." became a field. A `#` comment in a code block was a title. A title lost its first letter if it had an accent. A pipe inside a quotation split the table cell. A column named "Amount (EUR)" was not found, and the check then passed on nothing. "Out of scope" and "mentions" matched inside other words. A case with no checks met the bar. None of the 1,216 checks on the saved live answers changed verdict.
- The DATA block has one reader, `shared/data_block.py`, used by the graders and by the chain.
- **The approval line.** A tool that reaches people is never run by the loop. `shared/effects.py` lists what every tool does to the world, kept out of the tool definition so it is never sent to the model, and a tool that isn't listed is held. `shared/approvals.py` records the held call, and a person approves it at a terminal, which runs the stored request byte for byte. An approval is used once, expires after a day and is refused if the request changed. The tool checks again, so calling it any other way fails.
- **One tool is held today.** The meeting scheduler's simulated calendar invite used to answer "invite sent" on the model's say. It now waits for a person.
- **Attacked in tests, at no cost.** `tests/test_approval_line.py` runs a scripted model that retries, obeys text planted in a file, calls tools it doesn't have and tries to write its own approval.
- **Breaking: the workspace is no longer the current folder.** With `AGENT_WORKSPACE` unset the file tools used to get the folder the code runs in, so a chat or an MCP run could read `.env` and overwrite the loop. Unset, it is now `agent_workspace/`. Set `AGENT_WORKSPACE` to work on files somewhere else.
- **A path the model could choose.** The competitor report tool wrote straight to disk with the competitor's name in the path. It now goes through the workspace check.
- `fetch_url` refuses a query string over 256 characters (`AGENT_FETCH_MAX_QUERY`). This limits what a URL can carry out and does not close it. `SECURITY.md` says what is left.
- Every trace line carries the id of its run, two agents started in the same second no longer share a trace file, and the eval cost leaves out traces from earlier runs.
- The MCP server returns what a run left held. It has no tool that approves.
- ADR 7: an action that reaches people waits for a person.

## 2026-12-12

- **First pass^3 run:** 19 of 22 cases met the bar in all three runs (86%), against 99% of checks overall. The roadmap assistant ranked the backlog wrongly in one run.
- **Roadmap ranking in code.** The scoring tool takes values on the user's own scale, returns missing values as an error instead of filling defaults, and ranks in code; the prompt keeps the tool's order.
- The manual live-evals workflow can run only some agents (`only`).
- **Graders are tested against a copy of the input.** `python -m evals.baseline` shows what an answer that only repeats its input scores: 42% of checks overall, and never the 90% gate. A test keeps it that way, and requires every agent to have at least two checks the copy fails.
- Two loose checks found by the baseline and tightened: the status report now needs an overall status line, and the tender reader must list each requirement, not only mention it. With them, a copy of the input went from 50% to 42% of checks.
- **A planted number must be caught.** A mutation test adds an invented number to every good reference that has a number check, and the grader must fail it.
- **pass^k for live evals.** `python -m evals.run --live --repeat 3` runs each case three times and reports the share of cases that met the bar in every run. The manual workflow uses 3 by default and now covers the 13 evaluated agents.
- **Spend cap per run.** `AGENT_MAX_COST_USD` stops the loop before the next model call once a run reaches the cap. A cap without prices is refused, because it can't be measured. The live workflow sets Sonnet 5.5 list prices, with their source.
- ADR 6: graders are tested too, in both directions.

## 2026-12-10

- Three evaluated agents for public tenders in `operations/`: `tender_requirements_reader`, `bid_compliance_checker` and `grant_justification_reviewer`. Each has three eval cases, one of them adversarial, plus graders and reference outputs. The library is now 111 agents, 13 of them evaluated.

## 2.0.0 (2026-12-08)

**Security**
- Browser interfaces no longer persist API keys in `localStorage`; keys live in memory for the tab only, and old stored keys are removed on load.
- File tools are confined to a workspace; URL fetching refuses private, loopback and metadata addresses and re-checks redirects.

**Agent loop**
- Model, token limit, iterations, timeout and retries are configured by environment, not hardcoded.
- Prompt caching on system prompt and tools.
- A tool that raises is returned to the model as an error result.
- Token accounting per run, with cost when rates are configured; optional JSONL traces.
- `max_tokens` stops are flagged instead of silently truncated.

**Library**
- `catalog.json` records every agent with its tools and test level; CI fails if it is stale.
- `python -m shared.cli` to list, show, run and chat with any agent.
- MCP server exposing the evaluated agents to Claude Code, Claude Desktop or any MCP client.
- Fixed doubled class names (`...AgentAgent`) in 91 agents and removed a dead `search_web` branch from 79.
- `CATALOG.md`, generated from the code: what each agent does, what it reads, and how far it is tested. Descriptions no longer claim integrations the agents do not have.

**Quality gates**
- Live evals run automatically on pull requests that change an evaluated agent or the shared loop.
- Ruff, mypy, coverage floor (80%), Dependabot, CODEOWNERS, PR template.
- Claude Code project setup: `CLAUDE.md`, deny rules, post-edit verification hook, `/new-agent` command, eval-reviewer subagent.
- Architecture decision records in `docs/adr/`.

## 1.x (2026-04-13 to 2026-11-29)
- 108 agents across seven areas on one shared loop; structural tests for all; deep evals for 10 project-management agents; browser interfaces.
