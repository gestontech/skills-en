---
name: objc-concurrency
description: Use Grand Central Dispatch well. Category: Language-specific practices.
---

# objc-concurrency

## When to use
Use Grand Central Dispatch well.

## Rules
1. Never block the main queue.
2. Use serial queues to protect state.
3. Avoid deadlocks with sync on the current queue.
4. Use barriers for readers and writers.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
