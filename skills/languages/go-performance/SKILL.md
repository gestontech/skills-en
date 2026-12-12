---
name: go-performance
description: "Speed up Go code. Category: Language-specific practices."
---

# go-performance

## When to use
Speed up Go code.

## Rules
1. Profile with pprof before changing code.
2. Preallocate slices and avoid needless allocations.
3. Change one thing and measure again.
4. Keep the benchmark in the repository.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
