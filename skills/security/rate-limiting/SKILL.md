---
name: rate-limiting
description: "Limit requests. Category: Security."
---

# rate-limiting

## When to use
Limit requests.

## Rules
1. Limit by user, IP and endpoint.
2. Use stricter limits on login and reset.
3. Return 429 with Retry-After.
4. Alert on sustained abuse.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
