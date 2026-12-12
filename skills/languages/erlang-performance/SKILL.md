---
name: erlang-performance
description: "Speed up Erlang code. Category: Language-specific practices."
---

# erlang-performance

## When to use
Speed up Erlang code.

## Rules
1. Profile with fprof, eprof and recon before changing code.
2. Avoid large messages and long mailboxes.
3. Change one thing and measure again.
4. Keep the benchmark in the repository.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
