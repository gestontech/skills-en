---
name: python-security
description: "Avoid common Python security traps. Category: Language-specific practices."
---

# python-security

## When to use
Avoid common Python security traps.

## Rules
1. Never unpickle untrusted data or call eval on input.
2. Validate and encode all untrusted input.
3. Keep secrets out of the source code.
4. Run pip-audit and keep dependencies patched.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
