---
name: scheduled-tasks
description: Run jobs on a schedule. Category: Backend engineering.
---

# scheduled-tasks

## When to use
Run jobs on a schedule.

## Rules
1. Make each run idempotent.
2. Lock to avoid overlap.
3. Alert on missed runs.
4. Log duration.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
