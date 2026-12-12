---
name: javascript-concurrency
description: "Write safe concurrent JavaScript. Category: Language-specific practices."
---

# javascript-concurrency

## When to use
Write safe concurrent JavaScript.

## Rules
1. Never block the event loop and await every promise.
2. Avoid shared mutable state across async callbacks.
3. Protect shared state or avoid sharing it.
4. Set timeouts and a way to cancel work.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
