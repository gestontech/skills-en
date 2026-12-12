---
name: webhook-handling
description: "Receive webhooks safely. Category: Bots & messaging."
---

# webhook-handling

## When to use
Receive webhooks safely.

## Rules
1. Verify the signature of every request.
2. Respond quickly and process in the background.
3. Make handlers idempotent.
4. Reject old or repeated events.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
