---
name: retries-backoff
description: Retry without causing storms. Category: Backend engineering.
---

# retries-backoff

## When to use
Retry without causing storms.

## Rules
1. Retry only transient errors.
2. Exponential backoff with jitter.
3. Cap attempts.
4. Log each retry.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
