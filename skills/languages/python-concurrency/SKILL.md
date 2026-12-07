---
name: python-concurrency
description: Pick the right concurrency model. Category: Language-specific practices.
---

# python-concurrency

## When to use
Pick the right concurrency model.

## Rules
1. Use asyncio for many network waits.
2. Use processes for CPU-bound work.
3. Never block the event loop.
4. Always set timeouts.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
