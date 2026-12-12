---
name: elixir-security
description: "Avoid common Elixir security traps. Category: Language-specific practices."
---

# elixir-security

## When to use
Avoid common Elixir security traps.

## Rules
1. Never convert user input to atoms.
2. Validate and encode all untrusted input.
3. Keep secrets out of the source code.
4. Run mix deps.audit and keep dependencies patched.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
