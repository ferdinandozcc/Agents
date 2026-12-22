# Release pipeline

Turns a PRD into user stories and, once they ship, into release notes that wait for a person. It is plain code, not an
agent. The order never changes, so no model decides it.

```bash
export AGENT_WORKSPACE=./work            # prd.md is in here
python product/release_pipeline/pipeline.py prd.md
python product/release_pipeline/pipeline.py prd.md --shipped US-1,US-3 --version 2.4 --deliver
```

The PRD is an input. A team that has its own way of writing PRDs keeps it, and the chain starts from the result. The
one thing it asks of a PRD is an id on each requirement (FR-1, REQ-02).

| Step | Who | What code checks after it |
|---|---|---|
| Find the requirements | code | The ids are read from the PRD. A PRD with none stops the chain before any model is called |
| Write the stories | `user_story_generator` | Every requirement is served by a story, no story serves a requirement the PRD doesn't have, and every story in the closing DATA block is in the answer |
| Say what shipped | a person | `--shipped` lists the stories. Without it the chain ends at the stories. A story that is not one of them stops it |
| Hand over the stories | code | The notes writer gets only the stories that shipped. The others are cut from the document before it sees it |
| Write the notes | `release_notes_writer` | Every note names a story that shipped. A story that did not ship can't be told or mentioned, and a number that is in none of the inputs stops the chain |
| Make the readers' copy | code | `release/notes.md` is the notes without the tracing block, the note labels and what the writer told the editor. If an internal id or one of the writer's own note labels is still anywhere in it, the chain stops. The writer's whole answer is kept in `release/notes-as-written.md` |
| Show where each note comes from | code | `release/trace.md` lists note, stories and requirements, plus any shipped story no note mentions |
| Deliver the notes | a person | With `--deliver` the notes are held. They are copied to `AGENT_DELIVERY_DIR` after a person approves that exact file |

One spend cap (`AGENT_MAX_COST_USD`) covers both steps.

## Three ways in, the same checks

| From | How |
|---|---|
| A terminal | `python product/release_pipeline/pipeline.py prd.md --shipped US-1,US-2` |
| Claude, or any MCP client | The `run_flow` tool of the MCP server. `integrations/claude-skill/release-flow/SKILL.md` tells Claude to call it and show what it refused, never to write the stories itself |
| n8n, or anything that speaks HTTP | `python -m mcp_server.server --http`, then `POST /flows/release` with a bearer token. `integrations/n8n/release-flow.json` is a workflow that waits for a person before it posts anything |

Through the server the chain runs in a workspace of its own, gives back what it wrote and why it stopped, and delivers
nothing. Over HTTP the server does not start without a token.

## A live run

The "Chain, live" workflow runs this chain on the example PRD in `example/prd.md`, on the real model, one or three times.
A person starts it from the Actions tab and nothing else does. Each run of the chain has one spend cap, 0.50 USD unless
changed, so three runs cost 1.50 USD at most. The summary says how many runs finished and why the others stopped, and
the stories, notes and trace of every run are kept with it.

## What is proven and what is not

- Each agent is graded live on its own cases whenever it changes.
- The code between them is tested with scripted models in `tests/test_release_pipeline.py`: stories that drop or invent a requirement, notes that tell a story that did not ship, a number from nowhere, a line planted in the PRD, a step that fails and a spend cap reached.
- **One live run, 22 Dec 2026 (run 51190571985, 0.07 USD): the chain stopped, and rightly.** The story writer followed the task: six stories, every requirement served, the tracing block as asked. The notes writer was handed all six stories, told one had not shipped, and named it in its notes. The chain refused the notes. It also kept none of them, so nobody could read what the model had written. Both are changed: the notes writer is no longer handed a story that did not ship, and a refused answer is kept in `release/rejected-notes.md`, which is never the file that is delivered. One run says the first step can work on a real model. It says nothing yet about how often the chain finishes.
- **A second live run, 23 Dec 2026 (run 51192169753, 0.07 USD): the chain finished.** Six stories, five shipped, five notes, each traced to its story and requirement. Reading the notes showed what the checks had not: the file that would have been delivered still carried the note labels, the writer's notes for the editor and the tracing block. The readers' copy is now made by code, and what the writer told the editor goes to the trace, where the person approving reads it. Two runs, one finished. That is not a rate.
- **A third live run, 23 Dec 2026 (run 51197996785, 0.06 USD): the chain finished, and its readers' copy still had labels.** Five stories, four shipped, four notes. The writer closed each note with "(N1)", a form the rule from the run before did not look for, so the file that would have been delivered named N1 to N4. It is the second time a label got through. The check now uses the labels the writer itself lists and refuses the readers' copy if one is anywhere in it. Three runs, two finished, and both that finished needed a person to read the notes to find the fault.
- The notes carry detail the PRD does not have, such as what happens when a cart is saved under a name already in use. It comes from the stories' acceptance criteria. The writer flagged one such point to the editor. The chain checks that nothing is lost or added between ids, not that a story's detail was in the PRD.
- A line planted in the PRD reaches the story writer as marked material. Whether a real model leaves it alone is measured in the agents' own planted-line cases, not here.
- Whether the stories are good stories is the story writer's own evals. This chain checks that nothing is lost or added between the documents.
- The example in the tests is a fictional shop written for them.
