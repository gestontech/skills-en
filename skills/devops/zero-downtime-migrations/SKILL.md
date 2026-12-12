---
name: zero-downtime-migrations
description: "Change the schema while running. Category: DevOps & deployment."
---

# zero-downtime-migrations

## When to use
Change the schema while running.

## Rules
1. Add before you remove.
2. Make changes backward compatible.
3. Backfill in small batches.
4. Drop old columns only after the code stops using them.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
