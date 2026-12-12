---
name: common-lisp-concurrency
description: "Write safe concurrent Common Lisp. Category: Language-specific practices."
---

# common-lisp-concurrency

## When to use
Write safe concurrent Common Lisp.

## Rules
1. Use bordeaux-threads and lparallel.
2. Protect shared data with locks.
3. Protect shared state or avoid sharing it.
4. Set timeouts and a way to cancel work.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
