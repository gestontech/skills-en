---
name: kotlin-performance
description: "Speed up Kotlin code. Category: Language-specific practices."
---

# kotlin-performance

## When to use
Speed up Kotlin code.

## Rules
1. Profile with JFR and Android Profiler before changing code.
2. Avoid needless allocations and blocking calls in coroutines.
3. Change one thing and measure again.
4. Keep the benchmark in the repository.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
