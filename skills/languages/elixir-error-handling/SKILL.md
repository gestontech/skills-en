---
name: elixir-error-handling
description: Handle Elixir errors. Category: Language-specific practices.
---

# elixir-error-handling

## When to use
Handle Elixir errors.

## Rules
1. Return ok and error tuples for expected failures.
2. Use with for chains.
3. Let unexpected failures crash under supervision.
4. Avoid rescuing everything.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
