---
name: fortran-concurrency
description: "Write safe concurrent Fortran. Category: Language-specific practices."
---

# fortran-concurrency

## When to use
Write safe concurrent Fortran.

## Rules
1. Use OpenMP, coarrays or MPI with care.
2. Run thread sanitizers and check data sharing clauses.
3. Protect shared state or avoid sharing it.
4. Set timeouts and a way to cancel work.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
