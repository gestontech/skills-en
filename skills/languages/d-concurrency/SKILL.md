---
name: d-concurrency
description: "Write safe concurrent D. Category: Language-specific practices."
---

# d-concurrency

## When to use
Write safe concurrent D.

## Rules
1. Use std.concurrency and parallelism with message passing.
2. Avoid shared state or mark it shared with care.
3. Protect shared state or avoid sharing it.
4. Set timeouts and a way to cancel work.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
