---
name: bash-concurrency
description: Run tasks in parallel safely. Category: Language-specific practices.
---

# bash-concurrency

## When to use
Run tasks in parallel safely.

## Rules
1. Use xargs -P or GNU parallel.
2. Wait for background jobs.
3. Use flock for locks.
4. Collect exit codes.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
