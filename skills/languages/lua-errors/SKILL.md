---
name: lua-errors
description: "Handle errors in Lua. Category: Language-specific practices."
---

# lua-errors

## When to use
Handle errors in Lua.

## Rules
1. Use pcall and error with tables and clear messages.
2. Add context when you pass an error up.
3. Never swallow an error silently.
4. Show users a clear message and log the details.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
