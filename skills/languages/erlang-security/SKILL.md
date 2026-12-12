---
name: erlang-security
description: "Avoid common Erlang security traps. Category: Language-specific practices."
---

# erlang-security

## When to use
Avoid common Erlang security traps.

## Rules
1. Never convert untrusted input to atoms.
2. Validate and encode all untrusted input.
3. Keep secrets out of the source code.
4. Run rebar3 audit and advisories and keep dependencies patched.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
