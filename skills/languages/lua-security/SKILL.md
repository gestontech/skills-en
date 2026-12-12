---
name: lua-security
description: "Avoid common Lua security traps. Category: Language-specific practices."
---

# lua-security

## When to use
Avoid common Lua security traps.

## Rules
1. Never load untrusted code with load or loadstring.
2. Validate and encode all untrusted input.
3. Keep secrets out of the source code.
4. Run dependency review and keep dependencies patched.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
