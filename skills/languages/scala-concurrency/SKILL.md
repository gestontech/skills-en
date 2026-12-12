---
name: scala-concurrency
description: "Write safe concurrent Scala. Category: Language-specific practices."
---

# scala-concurrency

## When to use
Write safe concurrent Scala.

## Rules
1. Use Futures, cats-effect or ZIO and keep data immutable.
2. Prefer immutable data and avoid shared mutable state.
3. Protect shared state or avoid sharing it.
4. Set timeouts and a way to cancel work.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
