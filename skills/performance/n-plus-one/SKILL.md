---
name: n-plus-one
description: Avoid N plus one queries. Category: Performance.
---

# n-plus-one

## When to use
Avoid N plus one queries.

## Rules
1. Load related data in one query.
2. Use joins or batch loading.
3. Count queries in tests.
4. Watch for loops that query.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
