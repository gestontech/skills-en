---
name: c-security
description: "Avoid common C security traps. Category: Language-specific practices."
---

# c-security

## When to use
Avoid common C security traps.

## Rules
1. Never use unbounded string functions.
2. Validate and encode all untrusted input.
3. Keep secrets out of the source code.
4. Run a static analyzer and advisories and keep dependencies patched.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
