---
name: idempotent-endpoints
description: Make retries safe. Category: Backend engineering.
---

# idempotent-endpoints

## When to use
Make retries safe.

## Rules
1. Accept an idempotency key.
2. Store the result by key.
3. Return the same response on repeat.
4. Expire keys after a day.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
