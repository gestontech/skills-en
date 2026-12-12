---
name: go-errors
description: "Handle errors in Go. Category: Language-specific practices."
---

# go-errors

## When to use
Handle errors in Go.

## Rules
1. Return errors, wrap them with %w and check them every time.
2. Add context when you pass an error up.
3. Never swallow an error silently.
4. Show users a clear message and log the details.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
