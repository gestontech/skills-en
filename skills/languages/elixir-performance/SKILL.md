---
name: elixir-performance
description: "Speed up Elixir code. Category: Language-specific practices."
---

# elixir-performance

## When to use
Speed up Elixir code.

## Rules
1. Profile with :observer and Benchee before changing code.
2. Avoid large message copies and long-running mailboxes.
3. Change one thing and measure again.
4. Keep the benchmark in the repository.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
