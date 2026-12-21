# Tender pipeline

Reads a tender, checks a company's evidence against it and writes a decision memo. It is plain code, not an agent.
The order never changes, so no model decides it.

```bash
export AGENT_WORKSPACE=./work            # tender.md and evidence.md are in here
python operations/tender_pipeline/pipeline.py tender.md evidence.md
python operations/tender_pipeline/pipeline.py tender.md evidence.md --deliver
```

| Step | Who | What code checks after it |
|---|---|---|
| Read the tender | `tender_requirements_reader` | The answer ends with a DATA block of requirement ids, or the chain stops |
| Check the evidence | `bid_compliance_checker` | Every id has a verdict and no other id appears. GO with an open gap is refused. A number that is in none of the inputs stops the chain |
| Write the memo | code | It goes to `bid/decision.md` in the workspace |
| Deliver it | a person | With `--deliver` the memo is held. It is copied to `AGENT_DELIVERY_DIR` after a person approves that exact file |

One spend cap (`AGENT_MAX_COST_USD`) covers both steps.

## What is proven and what is not

- Each agent is graded live on its own cases whenever it changes.
- The code between them is tested with scripted models in `tests/test_tender_pipeline.py`, including a reader that fails, a checker that drops or invents a requirement, and a line planted in the tender.
- The chain as a whole has not been run on a real model. Until it has, nothing here says how often it finishes.
- The quotes the reader gives are checked word for word in its evals, not again in the chain.
