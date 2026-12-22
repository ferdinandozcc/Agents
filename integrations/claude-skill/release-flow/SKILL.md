---
name: release-flow
description: Turn a PRD into user stories and release notes through the checked release chain, and show what it refused. Use when someone asks for stories or release notes from a PRD and the agents MCP server is connected.
---

# Release flow

The work is done by a coded chain behind the `agents` MCP server, tool `run_flow`. Your job is to call it and to show
what it returned. You do not write the stories or the notes yourself, because then nothing has checked them.

## Steps

1. Get the PRD as text. Each requirement needs an id (FR-1, REQ-02). If it has none, say so and ask for them. Do not add
   ids yourself: the ids are how the team traces a story back to what it agreed.
2. Ask which stories shipped only if release notes are wanted. Without that list the chain ends at the stories.
3. Call `run_flow` with `flow_name` "release", `document` the PRD, and, for notes, `shipped` and `version`.
4. Show the result:
   - **status done**: show `release/trace.md` first, then the stories or the notes. The trace says where each note comes
     from and what the writer told the editor. Point out anything listed under "Shipped and in no note".
   - **status stopped**: give the `reason` word for word, and show the refused document if there is one
     (`release/rejected-notes.md` or `release/rejected-stories.md`). Say what would have to change in the PRD or in what
     shipped. Do not fix the refused document yourself and present it as the result.

## What you never do

- Rewrite, complete or "improve" the stories or notes after the chain returned them. If they need changing, the PRD or
  the list of shipped stories changes and the chain runs again.
- Send, post or publish the notes anywhere. The chain delivers nothing, and a person approves before anything leaves.
- Say the chain checked more than it did. It checks that every requirement has a story, that every note comes from a
  story that shipped, and that the notes have no number from nowhere. It does not check that a story's detail was in
  the PRD.

If the `agents` server or its `run_flow` tool is not connected, say that, and do not do the work in its place.
