---
name: typescript-concurrency
description: "Write safe concurrent TypeScript. Category: Language-specific practices."
---

# typescript-concurrency

## When to use
Write safe concurrent TypeScript.

## Rules
1. Await every promise and use AbortController to cancel work.
2. Avoid shared mutable state across async callbacks.
3. Protect shared state or avoid sharing it.
4. Set timeouts and a way to cancel work.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
