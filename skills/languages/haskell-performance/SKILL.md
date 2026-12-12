---
name: haskell-performance
description: "Speed up Haskell code. Category: Language-specific practices."
---

# haskell-performance

## When to use
Speed up Haskell code.

## Rules
1. Profile with GHC profiling and criterion before changing code.
2. Avoid space leaks with strictness where needed.
3. Change one thing and measure again.
4. Keep the benchmark in the repository.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
