---
name: background-jobs
description: "Run slow work off the request. Category: Backend engineering."
---

# background-jobs

## When to use
Run slow work off the request.

## Rules
1. Move slow work out of the request.
2. Make jobs idempotent.
3. Retry with a limit and backoff.
4. Monitor the queue length and failures.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
