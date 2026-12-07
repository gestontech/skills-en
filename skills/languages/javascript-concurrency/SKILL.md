---
name: javascript-concurrency
description: Run async work well. Category: Language-specific practices.
---

# javascript-concurrency

## When to use
Run async work well.

## Rules
1. Use Promise.all for independent tasks.
2. Use allSettled when failures are tolerable.
3. Cancel with AbortController.
4. Never block the event loop.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
