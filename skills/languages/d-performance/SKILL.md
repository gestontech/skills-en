---
name: d-performance
description: "Speed up D code. Category: Language-specific practices."
---

# d-performance

## When to use
Speed up D code.

## Rules
1. Profile with perf and the profile build before changing code.
2. Use ranges and avoid garbage collector pressure in hot code.
3. Change one thing and measure again.
4. Keep the benchmark in the repository.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
