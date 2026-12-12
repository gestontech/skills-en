---
name: fortran-security
description: "Avoid common Fortran security traps. Category: Language-specific practices."
---

# fortran-security

## When to use
Avoid common Fortran security traps.

## Rules
1. Check array bounds in tests and validate input sizes.
2. Validate and encode all untrusted input.
3. Keep secrets out of the source code.
4. Run a static analyzer and advisories and keep dependencies patched.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
