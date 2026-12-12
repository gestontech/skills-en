---
name: error-handling
description: "Handle errors without hiding them. Category: Code quality."
---

# error-handling

## When to use
Handle errors without hiding them.

## Rules
1. Handle errors where you can act on them.
2. Keep the original cause when you rethrow.
3. Fail fast on invalid state.
4. Never swallow an error silently.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
