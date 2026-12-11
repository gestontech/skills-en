---
name: error-formats
description: "Return useful errors. Category: API design."
---

# error-formats

## When to use
Return useful errors.

## Rules
1. Use one error shape everywhere.
2. Include a stable code and a human message.
3. Return the right status.
4. Never leak internals.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
