---
name: haskell-concurrency
description: "Write safe concurrent Haskell. Category: Language-specific practices."
---

# haskell-concurrency

## When to use
Write safe concurrent Haskell.

## Rules
1. Use STM, MVar and async.
2. Prefer immutable data and STM to manual locks.
3. Protect shared state or avoid sharing it.
4. Set timeouts and a way to cancel work.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
