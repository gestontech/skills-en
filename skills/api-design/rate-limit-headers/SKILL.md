---
name: rate-limit-headers
description: "Communicate limits. Category: API design."
---

# rate-limit-headers

## When to use
Communicate limits.

## Rules
1. Return limit, remaining and reset headers.
2. Send 429 with retry-after.
3. Document limits.
4. Allow higher plans.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
