---
name: session-retro
description: End-of-session review: what wasted time and how to prevent it (instructions, tests, tooling).
disable-model-invocation: true
---

# session-retro

## Goal
Improve the agent’s environment after every session.

## When to use
After a long or frustrating session.

## Steps
1. Reread the session and note each blockage or repeated error.
2. For each, find the cause: missing instruction, missing test, wrong tool.
3. Propose one concrete fix (a line in AGENTS.md, a test, a script).
4. Rank from most to least costly.

## Rules
- Five proposals at most.
- Each proposal is an action under 10 minutes.
- Apply nothing without approval.

## Expected output
List of up to 5 improvements.

## Evals
See [EVALS.md](EVALS.md).
