---
name: perl-security
description: "Avoid common Perl security traps. Category: Language-specific practices."
---

# perl-security

## When to use
Avoid common Perl security traps.

## Rules
1. Use strict, warnings and taint mode, and never use string eval on input.
2. Validate and encode all untrusted input.
3. Keep secrets out of the source code.
4. Run cpan-audit and keep dependencies patched.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
