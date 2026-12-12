---
name: r-security
description: "Avoid common R security traps. Category: Language-specific practices."
---

# r-security

## When to use
Avoid common R security traps.

## Rules
1. Never eval or parse untrusted text.
2. Validate and encode all untrusted input.
3. Keep secrets out of the source code.
4. Run dependency review of package versions and keep dependencies patched.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
