---
name: go-concurrency
description: Use goroutines safely. Category: Language-specific practices.
---

# go-concurrency

## When to use
Use goroutines safely.

## Rules
1. Pass a context to every goroutine.
2. Let the sender close channels.
3. Use errgroup for groups of tasks.
4. Protect shared state with a mutex.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
