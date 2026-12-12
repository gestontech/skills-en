---
name: ruby-security
description: "Avoid common Ruby security traps. Category: Language-specific practices."
---

# ruby-security

## When to use
Avoid common Ruby security traps.

## Rules
1. Never pass user input to eval, send or system.
2. Validate and encode all untrusted input.
3. Keep secrets out of the source code.
4. Run bundler-audit and keep dependencies patched.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
