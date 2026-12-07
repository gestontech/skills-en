---
name: julia-concurrency
description: Use Julia parallelism. Category: Language-specific practices.
---

# julia-concurrency

## When to use
Use Julia parallelism.

## Rules
1. Use Threads.@spawn for tasks.
2. Use Distributed for multiple processes.
3. Avoid global mutable state.
4. Protect shared data with locks.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
