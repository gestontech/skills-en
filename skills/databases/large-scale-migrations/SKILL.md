---
name: large-scale-migrations
description: "Migrate big tables safely. Category: Databases."
---

# large-scale-migrations

## When to use
Migrate big tables safely.

## Rules
1. Add columns without defaults that lock.
2. Backfill in batches.
3. Build indexes concurrently.
4. Switch writes gradually.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
