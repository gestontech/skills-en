---
name: cobol-concurrency
description: "Write safe concurrent COBOL. Category: Language-specific practices."
---

# cobol-concurrency

## When to use
Write safe concurrent COBOL.

## Rules
1. Serialize access with file and record locking.
2. Use the transaction monitor rules for shared data.
3. Protect shared state or avoid sharing it.
4. Set timeouts and a way to cancel work.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
