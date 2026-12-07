---
name: lua-security
description: Sandbox Lua safely. Category: Language-specific practices.
---

# lua-security

## When to use
Sandbox Lua safely.

## Rules
1. Never load untrusted code in the full environment.
2. Restrict the environment table.
3. Avoid os.execute with input.
4. Set limits on execution time.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
