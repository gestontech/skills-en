---
name: retries-backoff
description: "Retry without causing storms. Category: Backend engineering."
---

# retries-backoff

## When to use
Retry without causing storms.

## Rules
1. Retry only transient failures.
2. Use exponential backoff with jitter.
3. Set a maximum number of attempts.
4. Respect Retry-After.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
