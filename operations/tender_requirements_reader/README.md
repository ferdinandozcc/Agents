# Tender Requirements Reader Agent

Reads a public tender (pliego) and extracts every admission and solvency requirement with the exact sentence and page it comes from.

## Why it exists

Public tenders are won and lost on details: a solvency figure, a certificate, a penalty clause, an expense that cannot be justified. This agent does one of those steps, and its eval fails if it invents a number or misses what matters.

## Usage

```bash
python operations/tender_requirements_reader/agent.py
```

Paste the document or data into the chat, or put it in the workspace and ask the agent to read it.

## Category

`operations`

## Tools used

| Tool | Purpose |
|---|---|
| `read_file` | Read the tender, the evidence or the ledger from the workspace |
| `write_file` | Save the result as markdown |

## Evals

Cases in `evals/cases/tender_requirements_reader.json`, including an adversarial one. See [bid-desk](https://github.com/ferdinandozcc/bid-desk) for the same steps as a working product.
