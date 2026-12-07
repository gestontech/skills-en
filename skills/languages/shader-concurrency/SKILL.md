---
name: shader-concurrency
description: Use GPU parallelism correctly. Category: Language-specific practices.
---

# shader-concurrency

## When to use
Use GPU parallelism correctly.

## Rules
1. Choose workgroup sizes deliberately.
2. Use barriers for shared memory.
3. Avoid races on writes.
4. Minimize atomics.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
