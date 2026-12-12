---
name: assembly-performance
description: "Speed up Assembly code. Category: Language-specific practices."
---

# assembly-performance

## When to use
Speed up Assembly code.

## Rules
1. Profile with perf and cycle counters before changing code.
2. Respect alignment, pipelines and cache lines.
3. Change one thing and measure again.
4. Keep the benchmark in the repository.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
