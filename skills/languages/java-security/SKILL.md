---
name: java-security
description: "Avoid common Java security traps. Category: Language-specific practices."
---

# java-security

## When to use
Avoid common Java security traps.

## Rules
1. Never deserialize untrusted data and use prepared statements.
2. Validate and encode all untrusted input.
3. Keep secrets out of the source code.
4. Run OWASP Dependency-Check and keep dependencies patched.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
