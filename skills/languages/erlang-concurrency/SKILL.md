---
name: erlang-concurrency
description: Use processes well. Category: Language-specific practices.
---

# erlang-concurrency

## When to use
Use processes well.

## Rules
1. One process per independent task.
2. Use gen_server for state.
3. Avoid large messages.
4. Monitor and link deliberately.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
