---
name: assembly-security
description: "Avoid common Assembly security traps. Category: Language-specific practices."
---

# assembly-security

## When to use
Avoid common Assembly security traps.

## Rules
1. Check every buffer bound and avoid executable stacks.
2. Validate and encode all untrusted input.
3. Keep secrets out of the source code.
4. Run a review of linked libraries and keep dependencies patched.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
