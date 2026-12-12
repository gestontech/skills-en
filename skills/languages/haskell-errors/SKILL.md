---
name: haskell-errors
description: "Handle errors in Haskell. Category: Language-specific practices."
---

# haskell-errors

## When to use
Handle errors in Haskell.

## Rules
1. Use Either and Maybe and avoid partial functions like head.
2. Add context when you pass an error up.
3. Never swallow an error silently.
4. Show users a clear message and log the details.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
