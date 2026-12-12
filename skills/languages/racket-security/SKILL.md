---
name: racket-security
description: "Avoid common Racket security traps. Category: Language-specific practices."
---

# racket-security

## When to use
Avoid common Racket security traps.

## Rules
1. Never eval untrusted input.
2. Validate and encode all untrusted input.
3. Keep secrets out of the source code.
4. Run a review of package advisories and keep dependencies patched.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
