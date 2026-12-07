---
name: elixir-concurrency
description: Use processes well. Category: Language-specific practices.
---

# elixir-concurrency

## When to use
Use processes well.

## Rules
1. Model state with GenServer.
2. Supervise every long-running process.
3. Use Task.async_stream with timeouts.
4. Keep messages small.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
