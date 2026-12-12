---
name: sql-concurrency
description: "Write safe concurrent SQL. Category: Language-specific practices."
---

# sql-concurrency

## When to use
Write safe concurrent SQL.

## Rules
1. Use transactions and the right isolation level.
2. Lock only what you need and keep transactions short.
3. Protect shared state or avoid sharing it.
4. Set timeouts and a way to cancel work.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
