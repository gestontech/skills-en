---
name: scala-errors
description: "Handle errors in Scala. Category: Language-specific practices."
---

# scala-errors

## When to use
Handle errors in Scala.

## Rules
1. Use Either, Try or Option instead of throwing exceptions.
2. Add context when you pass an error up.
3. Never swallow an error silently.
4. Show users a clear message and log the details.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
