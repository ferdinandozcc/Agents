# The release chain from n8n

`release-flow.json` is an n8n workflow that sends a PRD to the release chain, waits for a person to approve the notes
and only then reaches the step that posts them.

**This file has not been imported into n8n by its author.** It is written from n8n's documentation and checked here
only for its shape: valid JSON, every connection pointing at a node that exists, an approval step between the chain
and the posting step, and no token in it. The first import may need a node adjusted to your n8n version.

## Set it up

1. Start the server where n8n can reach it, with a token of your own (24 characters or more):

   ```bash
   export AGENTS_MCP_TOKEN="..."      # yours, never committed
   export ANTHROPIC_API_KEY="..."
   export AGENT_MAX_COST_USD=0.50     # one cap for each run of the chain
   python -m mcp_server.server --http
   ```

   It listens on this machine only (`127.0.0.1:8000`). To let another machine call it, set `AGENTS_MCP_HOST`, and put it
   behind HTTPS. The token is the only thing between the port and the agents.
2. In n8n, import `release-flow.json`.
3. Create a **Header Auth** credential with name `Authorization` and value `Bearer ` followed by your token, and choose
   it in the node "Run the release chain". Change the URL there if the server is not on the same machine.
4. Replace the example PRD in "The PRD and what shipped" with your own source, and the last node with where your team
   reads release notes.

## What each step does

| Node | What it does |
|---|---|
| The PRD and what shipped | Holds the PRD text, the stories that shipped (`["all"]`, `["all-but-last"]` or a list of ids) and the version |
| Run the release chain | One HTTP call. The chain answers `done` or `stopped` with the reason, the tracing and the documents |
| Did the chain finish? | A chain that stopped ends the workflow with its reason. Nothing is posted |
| Wait for a person to approve | Shows the trace and the notes in a form and waits. The trace comes first: it has what the writer told the editor |
| Approved? | Only an approval reaches the posting step |
| Post the notes where your team reads them | A placeholder. Replace it with your own node |

The chain itself delivers nothing. What n8n does with the answer after a person approves is the workflow's.

n8n also has an MCP Client node that can call the same server's `run_flow` tool at `/mcp` with the same token. This
workflow uses a plain HTTP call because its shape is the same in every recent n8n version.
