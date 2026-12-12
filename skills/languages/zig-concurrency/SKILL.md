---
name: zig-concurrency
description: "Write safe concurrent Zig. Category: Language-specific practices."
---

# zig-concurrency

## When to use
Write safe concurrent Zig.

## Rules
1. Use threads with explicit synchronization.
2. Run tests with the thread sanitizer when available.
3. Protect shared state or avoid sharing it.
4. Set timeouts and a way to cancel work.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
