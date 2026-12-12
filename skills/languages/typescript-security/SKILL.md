---
name: typescript-security
description: "Avoid common TypeScript security traps. Category: Language-specific practices."
---

# typescript-security

## When to use
Avoid common TypeScript security traps.

## Rules
1. Do not use any or type assertions to bypass validation.
2. Validate and encode all untrusted input.
3. Keep secrets out of the source code.
4. Run npm audit and keep dependencies patched.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
