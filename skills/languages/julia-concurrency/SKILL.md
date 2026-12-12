---
name: julia-concurrency
description: "Write safe concurrent Julia. Category: Language-specific practices."
---

# julia-concurrency

## When to use
Write safe concurrent Julia.

## Rules
1. Use Threads.@spawn and Distributed.
2. Avoid data races with locks or atomics.
3. Protect shared state or avoid sharing it.
4. Set timeouts and a way to cancel work.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
