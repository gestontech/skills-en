---
name: fsharp-performance
description: "Speed up F# code. Category: Language-specific practices."
---

# fsharp-performance

## When to use
Speed up F# code.

## Rules
1. Profile with dotnet-trace and BenchmarkDotNet before changing code.
2. Avoid needless allocations and inline hot functions.
3. Change one thing and measure again.
4. Keep the benchmark in the repository.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
