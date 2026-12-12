---
name: julia-security
description: "Avoid common Julia security traps. Category: Language-specific practices."
---

# julia-security

## When to use
Avoid common Julia security traps.

## Rules
1. Never eval untrusted input.
2. Validate and encode all untrusted input.
3. Keep secrets out of the source code.
4. Run Pkg audit and advisories and keep dependencies patched.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
