---
name: rust-concurrency
description: "Write safe concurrent Rust. Category: Language-specific practices."
---

# rust-concurrency

## When to use
Write safe concurrent Rust.

## Rules
1. Use threads or async with Send and Sync bounds.
2. Let the type system prevent data races and test with loom for tricky code.
3. Protect shared state or avoid sharing it.
4. Set timeouts and a way to cancel work.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
