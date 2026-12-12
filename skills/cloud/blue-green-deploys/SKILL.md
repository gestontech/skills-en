---
name: blue-green-deploys
description: "Switch versions without downtime. Category: Cloud & infrastructure."
---

# blue-green-deploys

## When to use
Switch versions without downtime.

## Rules
1. Keep two identical environments.
2. Deploy to the idle one and test it.
3. Switch traffic at the load balancer.
4. Keep the old one ready for rollback.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
