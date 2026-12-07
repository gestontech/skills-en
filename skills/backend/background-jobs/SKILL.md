---
name: background-jobs
description: Run slow work off the request. Category: Backend engineering.
---

# background-jobs

## When to use
Run slow work off the request.

## Rules
1. Queue anything over 1 second.
2. Make jobs idempotent.
3. Set timeouts.
4. Report job status.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
