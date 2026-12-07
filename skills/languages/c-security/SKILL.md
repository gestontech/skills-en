---
name: c-security
description: Avoid classic C vulnerabilities. Category: Language-specific practices.
---

# c-security

## When to use
Avoid classic C vulnerabilities.

## Rules
1. Never use gets or unbounded strcpy.
2. Use snprintf with sizes.
3. Check integer overflow before allocation.
4. Fuzz inputs.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
