---
name: lua-concurrency
description: "Write safe concurrent Lua. Category: Language-specific practices."
---

# lua-concurrency

## When to use
Write safe concurrent Lua.

## Rules
1. Use coroutines for cooperative tasks.
2. Avoid shared global state.
3. Protect shared state or avoid sharing it.
4. Set timeouts and a way to cancel work.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
