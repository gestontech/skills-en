---
name: csrf-protection
description: "Prevent cross-site request forgery. Category: Security."
---

# csrf-protection

## When to use
Prevent cross-site request forgery.

## Rules
1. Use anti-CSRF tokens on state-changing requests.
2. Set SameSite on session cookies.
3. Check the Origin header.
4. Never change state with GET.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
