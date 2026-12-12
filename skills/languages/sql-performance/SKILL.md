---
name: sql-performance
description: "Speed up SQL code. Category: Language-specific practices."
---

# sql-performance

## When to use
Speed up SQL code.

## Rules
1. Profile with EXPLAIN ANALYZE before changing code.
2. Index the columns you filter and join on and select only needed columns.
3. Change one thing and measure again.
4. Keep the benchmark in the repository.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
