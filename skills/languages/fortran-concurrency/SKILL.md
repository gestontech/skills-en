---
name: fortran-concurrency
description: Use Fortran parallelism. Category: Language-specific practices.
---

# fortran-concurrency

## When to use
Use Fortran parallelism.

## Rules
1. Use OpenMP for shared memory.
2. Use MPI for clusters.
3. Avoid race conditions on shared arrays.
4. Test with different thread counts.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
