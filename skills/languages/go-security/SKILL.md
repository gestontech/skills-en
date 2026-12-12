---
name: go-security
description: "Avoid common Go security traps. Category: Language-specific practices."
---

# go-security

## When to use
Avoid common Go security traps.

## Rules
1. Use parameterized queries and validate input at the boundary.
2. Validate and encode all untrusted input.
3. Keep secrets out of the source code.
4. Run govulncheck and keep dependencies patched.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
