---
name: common-lisp-performance
description: "Speed up Common Lisp code. Category: Language-specific practices."
---

# common-lisp-performance

## When to use
Speed up Common Lisp code.

## Rules
1. Profile with the statistical profiler sb-sprof before changing code.
2. Declare types in hot code and avoid consing.
3. Change one thing and measure again.
4. Keep the benchmark in the repository.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
