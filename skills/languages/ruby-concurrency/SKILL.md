---
name: ruby-concurrency
description: "Write safe concurrent Ruby. Category: Language-specific practices."
---

# ruby-concurrency

## When to use
Write safe concurrent Ruby.

## Rules
1. Use threads for I/O and processes or Ractors for CPU work.
2. Protect shared state with a Mutex or avoid sharing it.
3. Protect shared state or avoid sharing it.
4. Set timeouts and a way to cancel work.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
