---
name: r-performance
description: "Speed up R code. Category: Language-specific practices."
---

# r-performance

## When to use
Speed up R code.

## Rules
1. Profile with profvis and bench before changing code.
2. Vectorize instead of looping and preallocate results.
3. Change one thing and measure again.
4. Keep the benchmark in the repository.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
