---
name: powershell-performance
description: "Speed up PowerShell code. Category: Language-specific practices."
---

# powershell-performance

## When to use
Speed up PowerShell code.

## Rules
1. Profile with Measure-Command and Trace-Command before changing code.
2. Filter early and avoid slow pipelines on large data.
3. Change one thing and measure again.
4. Keep the benchmark in the repository.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
