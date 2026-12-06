---
name: write-for-agents
description: Write instructions an agent actually follows (AGENTS.md, skills): short, precise, verifiable.
---

# write-for-agents

## Goal
Instructions that agents really obey.

## When to use
Creating or revising AGENTS.md, CLAUDE.md or SKILL.md.

## Steps
1. Write the mission in one sentence.
2. List the exact commands (run, test, check).
3. Write rules as measurable actions.
4. Put rare details in separate files with a link.
5. Reread and delete any sentence that does not change behavior.

## Rules
- Under 100 lines per instructions file.
- No “be professional”: give a criterion.
- A skill description says when to use it.

## Expected output
A short, testable instructions file.

## Evals
See [EVALS.md](EVALS.md).
