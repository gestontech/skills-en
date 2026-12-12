---
name: erlang-errors
description: "Handle errors in Erlang. Category: Language-specific practices."
---

# erlang-errors

## When to use
Handle errors in Erlang.

## Rules
1. Let processes crash under a supervisor.
2. Add context when you pass an error up.
3. Never swallow an error silently.
4. Show users a clear message and log the details.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
