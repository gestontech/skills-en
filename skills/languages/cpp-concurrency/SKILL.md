---
name: cpp-concurrency
description: Write safe concurrent C++. Category: Language-specific practices.
---

# cpp-concurrency

## When to use
Write safe concurrent C++.

## Rules
1. Prefer std::jthread and std::scoped_lock.
2. Keep lock scopes short.
3. Use atomics only with care.
4. Run ThreadSanitizer.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
