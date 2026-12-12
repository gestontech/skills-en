---
name: bot-errors
description: "Handle outages. Category: Bots & messaging."
---

# bot-errors

## When to use
Handle outages.

## Rules
1. Catch every handler error.
2. Tell the user something went wrong and what to try.
3. Retry transient failures with backoff.
4. Alert the owner on repeated failures.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
