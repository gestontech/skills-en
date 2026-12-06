---
name: handoff
description: Summarize the conversation into a handoff document so another agent, or you tomorrow, can continue without loss.
disable-model-invocation: true
---

# handoff

## Goal
Never restart from zero when a conversation gets too long.

## When to use
End of session, or when the conversation is too long.

## Steps
1. Write HANDOFF.md.
2. Sections: goal, done, remaining, decisions and why, pitfalls, useful commands.
3. Add paths to the important files.
4. End with the exact next action.

## Rules
- One page maximum.
- No conversation history: only the current state.
- The next action fits in one sentence.

## Expected output
A HANDOFF.md file.

## Evals
See [EVALS.md](EVALS.md).
