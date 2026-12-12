---
name: backfills
description: "Reprocess history safely. Category: Data engineering."
---

# backfills

## When to use
Reprocess history safely.

## Rules
1. Run backfills in small, restartable chunks.
2. Make each chunk idempotent.
3. Throttle to protect production.
4. Verify counts against the source.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
