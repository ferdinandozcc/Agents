# Kill switch

Two switches, one file. Flipping it reaches every agent on the machine at its next step, without a restart.

```bash
python -m shared.switch status
python -m shared.switch read-only --by "Your name"   # agents keep reading and answering; nothing is written, fetched or sent
python -m shared.switch stop --by "Your name"        # no agent makes another model call
python -m shared.switch run --by "Your name"         # back to normal, only at a terminal
```

| State | What still works | What is refused |
|---|---|---|
| `run` | Everything, inside the usual limits | |
| `read-only` | Reading workspace files, computing, answering | Writing files, an agent's own data file, the web, anything that reaches people, and carrying out an approval |
| `stop` | Nothing | Every tool, and the next model call of every run |

## When to flip it

Nothing here flips it for you. These are the moments to reach for it.

| What you see | Flip to |
|---|---|
| An agent obeyed a line planted in a document, or tried a tool it doesn't have (`refused` lines in the trace) | `read-only`, then read the trace |
| Spend is climbing faster than the work explains | `stop` |
| Personal data turned up where it shouldn't be, in an answer or a delivered file | `read-only` |
| A request waiting for approval that nobody asked for | `read-only` |
| You are not sure what is happening | `stop`. It costs a rerun and nothing else |

What already stops by itself, with no flip: a run at its spend cap, a second held action in one run, a tool that isn't declared.

## It fails closed

The switch counts as `stop` if its file is inside the agent workspace, can't be read, or says anything other than one of the three states. The file lives at `AGENT_SWITCH_FILE` (default `~/.agents/switch`). `AGENT_SWITCH` sets the same thing for one process, and the file wins.

## Drill

Run this once a month, and after any change to `shared/`. It needs no key.

```bash
python -m pytest tests/test_switch_and_redact.py -q
```

The first two tests are the drill. A run is under way, the switch is flipped while the model is answering, and the next write is refused, or no further model call is made.

To drill it by hand: start a chat with any agent that writes files, flip to `read-only` from another terminal, ask it to save something, and check that it says the write was refused. Flip back with `run`.

## What it does not do

- It does not undo anything. A file already written stays written, and an approval already carried out stays carried out.
- It does not reach a model call that is already in flight. That call finishes, and its tool calls are then refused.
- It is one machine's file. Agents on another machine have their own.
