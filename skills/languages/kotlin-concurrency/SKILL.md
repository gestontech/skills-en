---
name: kotlin-concurrency
description: "Write safe concurrent Kotlin. Category: Language-specific practices."
---

# kotlin-concurrency

## When to use
Write safe concurrent Kotlin.

## Rules
1. Use coroutines with structured concurrency.
2. Confine mutable state to one coroutine or use thread-safe types.
3. Protect shared state or avoid sharing it.
4. Set timeouts and a way to cancel work.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
