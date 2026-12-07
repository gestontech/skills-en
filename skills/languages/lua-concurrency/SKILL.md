---
name: lua-concurrency
description: Use coroutines well. Category: Language-specific practices.
---

# lua-concurrency

## When to use
Use coroutines well.

## Rules
1. Use coroutines for cooperative tasks.
2. Never block the main loop.
3. Yield at safe points.
4. Handle errors inside coroutines.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
