---
name: c-concurrency
description: "Write safe concurrent C. Category: Language-specific practices."
---

# c-concurrency

## When to use
Write safe concurrent C.

## Rules
1. Use pthreads and keep locking rules simple.
2. Run ThreadSanitizer and Valgrind or AddressSanitizer.
3. Protect shared state or avoid sharing it.
4. Set timeouts and a way to cancel work.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
