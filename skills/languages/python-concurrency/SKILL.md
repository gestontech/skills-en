---
name: python-concurrency
description: "Write safe concurrent Python. Category: Language-specific practices."
---

# python-concurrency

## When to use
Write safe concurrent Python.

## Rules
1. Use asyncio for I/O work and processes for CPU work.
2. Protect shared state with locks or pass data through queues.
3. Protect shared state or avoid sharing it.
4. Set timeouts and a way to cancel work.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
