---
name: clojure-performance
description: "Speed up Clojure code. Category: Language-specific practices."
---

# clojure-performance

## When to use
Speed up Clojure code.

## Rules
1. Profile with Criterium and clj-async-profiler before changing code.
2. Avoid reflection and lazy sequence surprises.
3. Change one thing and measure again.
4. Keep the benchmark in the repository.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
