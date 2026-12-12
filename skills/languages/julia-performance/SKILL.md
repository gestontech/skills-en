---
name: julia-performance
description: "Speed up Julia code. Category: Language-specific practices."
---

# julia-performance

## When to use
Speed up Julia code.

## Rules
1. Profile with @profile and BenchmarkTools before changing code.
2. Keep functions type-stable and avoid globals in hot loops.
3. Change one thing and measure again.
4. Keep the benchmark in the repository.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
