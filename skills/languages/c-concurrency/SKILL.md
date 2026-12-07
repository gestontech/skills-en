---
name: c-concurrency
description: Use threads carefully in C. Category: Language-specific practices.
---

# c-concurrency

## When to use
Use threads carefully in C.

## Rules
1. Minimize shared mutable state.
2. Protect shared data with mutexes.
3. Lock in a fixed order.
4. Run ThreadSanitizer.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
