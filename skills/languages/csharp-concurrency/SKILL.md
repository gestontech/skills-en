---
name: csharp-concurrency
description: "Write safe concurrent C#. Category: Language-specific practices."
---

# csharp-concurrency

## When to use
Write safe concurrent C#.

## Rules
1. Use async and await with CancellationToken.
2. Protect shared state with locks or concurrent collections.
3. Protect shared state or avoid sharing it.
4. Set timeouts and a way to cancel work.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
