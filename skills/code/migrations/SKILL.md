---
name: migrations
description: "Change the database safely. Category: Code quality."
---

# migrations

## When to use
Change the database safely.

## Rules
1. Write every schema change as a versioned migration.
2. Make it reversible or document why not.
3. Run it on a copy of production first.
4. Deploy in small safe steps.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
