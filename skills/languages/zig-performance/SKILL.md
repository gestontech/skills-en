---
name: zig-performance
description: "Speed up Zig code. Category: Language-specific practices."
---

# zig-performance

## When to use
Speed up Zig code.

## Rules
1. Profile with perf and Tracy before changing code.
2. Choose allocators on purpose and avoid hidden allocations.
3. Change one thing and measure again.
4. Keep the benchmark in the repository.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
