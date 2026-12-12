---
name: dart-concurrency
description: "Write safe concurrent Dart. Category: Language-specific practices."
---

# dart-concurrency

## When to use
Write safe concurrent Dart.

## Rules
1. Use async and await and isolates for CPU work.
2. Do not share mutable state between isolates.
3. Protect shared state or avoid sharing it.
4. Set timeouts and a way to cancel work.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
