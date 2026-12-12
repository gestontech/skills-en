---
name: erlang-concurrency
description: "Write safe concurrent Erlang. Category: Language-specific practices."
---

# erlang-concurrency

## When to use
Write safe concurrent Erlang.

## Rules
1. Use processes and message passing under supervision.
2. Avoid shared state and use selective receive carefully.
3. Protect shared state or avoid sharing it.
4. Set timeouts and a way to cancel work.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
