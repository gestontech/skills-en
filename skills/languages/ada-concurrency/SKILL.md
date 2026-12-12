---
name: ada-concurrency
description: "Write safe concurrent Ada. Category: Language-specific practices."
---

# ada-concurrency

## When to use
Write safe concurrent Ada.

## Rules
1. Use tasks and protected objects.
2. Prefer protected objects to shared variables.
3. Protect shared state or avoid sharing it.
4. Set timeouts and a way to cancel work.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
