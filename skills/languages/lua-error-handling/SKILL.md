---
name: lua-error-handling
description: Handle Lua errors. Category: Language-specific practices.
---

# lua-error-handling

## When to use
Handle Lua errors.

## Rules
1. Use pcall or xpcall for risky calls.
2. Add tracebacks with xpcall.
3. Raise errors with tables for detail.
4. Return nil and a message for expected failures.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
