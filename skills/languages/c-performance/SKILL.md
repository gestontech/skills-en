---
name: c-performance
description: "Speed up C code. Category: Language-specific practices."
---

# c-performance

## When to use
Speed up C code.

## Rules
1. Profile with perf and gprof before changing code.
2. Avoid needless allocation and cache-unfriendly access.
3. Change one thing and measure again.
4. Keep the benchmark in the repository.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
