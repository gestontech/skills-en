---
name: elixir-errors
description: "Handle errors in Elixir. Category: Language-specific practices."
---

# elixir-errors

## When to use
Handle errors in Elixir.

## Rules
1. Return ok and error tuples and let supervised processes crash.
2. Add context when you pass an error up.
3. Never swallow an error silently.
4. Show users a clear message and log the details.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
