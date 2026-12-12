---
name: cpp-concurrency
description: "Write safe concurrent C++. Category: Language-specific practices."
---

# cpp-concurrency

## When to use
Write safe concurrent C++.

## Rules
1. Use std::thread, std::async and atomics with care.
2. Run ThreadSanitizer and AddressSanitizer in CI.
3. Protect shared state or avoid sharing it.
4. Set timeouts and a way to cancel work.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
