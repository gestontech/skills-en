---
name: php-concurrency
description: "Write safe concurrent PHP. Category: Language-specific practices."
---

# php-concurrency

## When to use
Write safe concurrent PHP.

## Rules
1. Use queues or workers for long tasks instead of threads.
2. Avoid shared state between requests and use atomic operations in storage.
3. Protect shared state or avoid sharing it.
4. Set timeouts and a way to cancel work.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
