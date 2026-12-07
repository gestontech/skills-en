---
name: erlang-error-handling
description: Handle Erlang failures. Category: Language-specific practices.
---

# erlang-error-handling

## When to use
Handle Erlang failures.

## Rules
1. Return tagged tuples for expected errors.
2. Let unexpected errors crash under supervision.
3. Use clear reasons.
4. Avoid catch-all patterns.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
