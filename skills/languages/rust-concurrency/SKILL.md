---
name: rust-concurrency
description: Use Rust concurrency safely. Category: Language-specific practices.
---

# rust-concurrency

## When to use
Use Rust concurrency safely.

## Rules
1. Use Send and Sync bounds.
2. Use tokio for async I/O.
3. Never block inside async tasks.
4. Prefer channels over shared locks.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
