---
name: terraform-concurrency
description: Avoid conflicting changes. Category: Language-specific practices.
---

# terraform-concurrency

## When to use
Avoid conflicting changes.

## Rules
1. Rely on state locking.
2. Never run two applies on one state.
3. Serialize pipelines per environment.
4. Mind the parallelism setting.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
