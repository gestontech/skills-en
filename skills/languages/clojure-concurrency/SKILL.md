---
name: clojure-concurrency
description: "Write safe concurrent Clojure. Category: Language-specific practices."
---

# clojure-concurrency

## When to use
Write safe concurrent Clojure.

## Rules
1. Use atoms, refs and core.async for coordination.
2. Keep data immutable and use atoms for shared state.
3. Protect shared state or avoid sharing it.
4. Set timeouts and a way to cancel work.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
