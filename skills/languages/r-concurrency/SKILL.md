---
name: r-concurrency
description: "Write safe concurrent R. Category: Language-specific practices."
---

# r-concurrency

## When to use
Write safe concurrent R.

## Rules
1. Use the future or parallel packages for parallel work.
2. Avoid shared state between workers.
3. Protect shared state or avoid sharing it.
4. Set timeouts and a way to cancel work.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
