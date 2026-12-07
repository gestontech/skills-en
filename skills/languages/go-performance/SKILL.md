---
name: go-performance
description: Speed up Go programs. Category: Language-specific practices.
---

# go-performance

## When to use
Speed up Go programs.

## Rules
1. Profile with pprof.
2. Preallocate slices and maps when size is known.
3. Reduce allocations in hot paths.
4. Benchmark with testing.B.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
