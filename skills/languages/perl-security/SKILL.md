---
name: perl-security
description: Avoid Perl security traps. Category: Language-specific practices.
---

# perl-security

## When to use
Avoid Perl security traps.

## Rules
1. Use taint mode for untrusted input.
2. Use DBI placeholders.
3. Use three-argument open.
4. Avoid shell strings in system calls.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
