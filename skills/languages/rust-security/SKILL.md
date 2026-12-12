---
name: rust-security
description: "Avoid common Rust security traps. Category: Language-specific practices."
---

# rust-security

## When to use
Avoid common Rust security traps.

## Rules
1. Keep unsafe blocks minimal, documented and reviewed.
2. Validate and encode all untrusted input.
3. Keep secrets out of the source code.
4. Run cargo audit and keep dependencies patched.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
