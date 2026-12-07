---
name: cobol-concurrency
description: Handle batch concurrency. Category: Language-specific practices.
---

# cobol-concurrency

## When to use
Handle batch concurrency.

## Rules
1. Schedule batch jobs explicitly.
2. Use record locking where files are shared.
3. Avoid long locks.
4. Restart safely after failure.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
