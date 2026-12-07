---
name: haskell-error-handling
description: Handle Haskell errors. Category: Language-specific practices.
---

# haskell-error-handling

## When to use
Handle Haskell errors.

## Rules
1. Use Maybe and Either.
2. Avoid partial functions like head and fromJust.
3. Use ExceptT for layered failures.
4. Handle IO exceptions at boundaries.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
