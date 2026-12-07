---
name: matlab-concurrency
description: Use MATLAB parallelism. Category: Language-specific practices.
---

# matlab-concurrency

## When to use
Use MATLAB parallelism.

## Rules
1. Use parfor for independent iterations.
2. Avoid sending large broadcast variables.
3. Preallocate outputs.
4. Check the pool size.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
