---
name: n-plus-one
description: "Avoid N plus one queries. Category: Performance."
---

# n-plus-one

## When to use
Avoid N plus one queries.

## Rules
1. Spot one query per item inside a loop.
2. Fetch related data with a join or an include.
3. Batch lookups by id.
4. Log query counts in tests.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
