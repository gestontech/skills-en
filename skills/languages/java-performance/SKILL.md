---
name: java-performance
description: "Speed up Java code. Category: Language-specific practices."
---

# java-performance

## When to use
Speed up Java code.

## Rules
1. Profile with JFR and a sampling profiler before changing code.
2. Avoid needless object creation in hot paths.
3. Change one thing and measure again.
4. Keep the benchmark in the repository.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
