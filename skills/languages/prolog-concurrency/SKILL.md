---
name: prolog-concurrency
description: Use Prolog threads carefully. Category: Language-specific practices.
---

# prolog-concurrency

## When to use
Use Prolog threads carefully.

## Rules
1. Use message queues between threads.
2. Protect shared dynamic facts.
3. Avoid global state.
4. Use mutexes where needed.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
