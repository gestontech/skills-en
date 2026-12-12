---
name: incremental-loads
description: "Load only what changed. Category: Data engineering."
---

# incremental-loads

## When to use
Load only what changed.

## Rules
1. Track a watermark such as updated_at.
2. Load only new and changed rows.
3. Handle deletes deliberately.
4. Reconcile totals regularly.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
