---
name: csharp-performance
description: "Speed up C# code. Category: Language-specific practices."
---

# csharp-performance

## When to use
Speed up C# code.

## Rules
1. Profile with dotnet-trace and BenchmarkDotNet before changing code.
2. Avoid boxing and needless allocations in hot paths.
3. Change one thing and measure again.
4. Keep the benchmark in the repository.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
