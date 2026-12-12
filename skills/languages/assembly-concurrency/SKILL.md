---
name: assembly-concurrency
description: "Write safe concurrent Assembly. Category: Language-specific practices."
---

# assembly-concurrency

## When to use
Write safe concurrent Assembly.

## Rules
1. Use atomic instructions and memory barriers.
2. Test under an emulator with race checks.
3. Protect shared state or avoid sharing it.
4. Set timeouts and a way to cancel work.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
