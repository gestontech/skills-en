---
name: bash-security
description: Avoid shell security traps. Category: Language-specific practices.
---

# bash-security

## When to use
Avoid shell security traps.

## Rules
1. Never eval user input.
2. Use mktemp for temporary files.
3. Validate arguments.
4. Avoid putting secrets on command lines.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
