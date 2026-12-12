---
name: crystal-performance
description: "Speed up Crystal code. Category: Language-specific practices."
---

# crystal-performance

## When to use
Speed up Crystal code.

## Rules
1. Profile with perf and the release build profiler before changing code.
2. Avoid allocations in hot paths.
3. Change one thing and measure again.
4. Keep the benchmark in the repository.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
