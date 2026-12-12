---
name: common-lisp-security
description: "Avoid common Common Lisp security traps. Category: Language-specific practices."
---

# common-lisp-security

## When to use
Avoid common Common Lisp security traps.

## Rules
1. Never read or eval untrusted data.
2. Validate and encode all untrusted input.
3. Keep secrets out of the source code.
4. Run a review of library advisories and keep dependencies patched.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
