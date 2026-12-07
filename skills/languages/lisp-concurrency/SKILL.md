---
name: lisp-concurrency
description: Use threads in Common Lisp. Category: Language-specific practices.
---

# lisp-concurrency

## When to use
Use threads in Common Lisp.

## Rules
1. Use bordeaux-threads for portability.
2. Use lparallel for data parallelism.
3. Protect shared data with locks.
4. Prefer immutable data.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
