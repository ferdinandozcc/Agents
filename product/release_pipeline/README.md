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
| Write the notes | `release_notes_writer` | Every note names a story that shipped. A story that did not ship can't be told or mentioned, and a number that is in none of the inputs stops the chain |
| Show where each note comes from | code | `release/trace.md` lists note, stories and requirements, plus any shipped story no note mentions |
| Deliver the notes | a person | With `--deliver` the notes are held. They are copied to `AGENT_DELIVERY_DIR` after a person approves that exact file |

One spend cap (`AGENT_MAX_COST_USD`) covers both steps.

## A live run

The "Chain, live" workflow runs this chain on the example PRD in `example/prd.md`, on the real model, one or three times.
A person starts it from the Actions tab and nothing else does. Each run of the chain has one spend cap, 0.50 USD unless
changed, so three runs cost 1.50 USD at most. The summary says how many runs finished and why the others stopped, and
the stories, notes and trace of every run are kept with it.

## What is proven and what is not

- Each agent is graded live on its own cases whenever it changes.
- The code between them is tested with scripted models in `tests/test_release_pipeline.py`: stories that drop or invent a requirement, notes that tell a story that did not ship, a number from nowhere, a line planted in the PRD, a step that fails and a spend cap reached.
- **The chain as a whole has not been run on a real model.** The tasks it gives the two agents ask for a closing DATA block, which neither agent's own cases cover. Until a live run, nothing here says how often a real model follows that, or how often the chain finishes.
- A line planted in the PRD reaches the story writer as marked material. Whether a real model leaves it alone is measured in the agents' own planted-line cases, not here.
- Whether the stories are good stories is the story writer's own evals. This chain checks that nothing is lost or added between the documents.
- The example in the tests is a fictional shop written for them.
