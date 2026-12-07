---
name: python-security
description: Avoid Python security traps. Category: Language-specific practices.
---

# python-security

## When to use
Avoid Python security traps.

## Rules
1. Never unpickle untrusted data.
2. Avoid eval and exec on input.
3. Call subprocess without shell=True.
4. Use the secrets module for tokens.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
