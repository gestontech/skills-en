---
name: rust-performance
description: "Speed up Rust code. Category: Language-specific practices."
---

# rust-performance

## When to use
Speed up Rust code.

## Rules
1. Profile with cargo flamegraph and criterion before changing code.
2. Avoid needless clones and allocations.
3. Change one thing and measure again.
4. Keep the benchmark in the repository.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
