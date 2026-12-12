---
name: fsharp-errors
description: "Handle errors in F#. Category: Language-specific practices."
---

# fsharp-errors

## When to use
Handle errors in F#.

## Rules
1. Use Result and Option instead of exceptions for expected failures.
2. Add context when you pass an error up.
3. Never swallow an error silently.
4. Show users a clear message and log the details.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
