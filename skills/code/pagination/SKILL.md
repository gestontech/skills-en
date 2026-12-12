---
name: pagination
description: "Page through big lists. Category: Code quality."
---

# pagination

## When to use
Page through big lists.

## Rules
1. Never return an unbounded list.
2. Prefer cursors for large or changing data.
3. Return the next cursor and a total only if cheap.
4. Set a maximum page size.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
