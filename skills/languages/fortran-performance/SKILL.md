---
name: fortran-performance
description: "Speed up Fortran code. Category: Language-specific practices."
---

# fortran-performance

## When to use
Speed up Fortran code.

## Rules
1. Profile with gprof and perf before changing code.
2. Keep arrays contiguous and loops cache friendly.
3. Change one thing and measure again.
4. Keep the benchmark in the repository.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
