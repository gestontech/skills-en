---
name: go-concurrency
description: "Write safe concurrent Go. Category: Language-specific practices."
---

# go-concurrency

## When to use
Write safe concurrent Go.

## Rules
1. Use goroutines with context for cancellation and channels for ownership.
2. Run tests with the race detector, go test -race.
3. Protect shared state or avoid sharing it.
4. Set timeouts and a way to cancel work.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
