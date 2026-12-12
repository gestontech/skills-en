---
name: idempotent-endpoints
description: "Make retries safe. Category: Backend engineering."
---

# idempotent-endpoints

## When to use
Make retries safe.

## Rules
1. Accept an idempotency key for unsafe operations.
2. Store the first result and return it again.
3. Make PUT and DELETE naturally repeatable.
4. Expire old keys.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
