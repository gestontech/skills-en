---
name: clojure-errors
description: "Handle errors in Clojure. Category: Language-specific practices."
---

# clojure-errors

## When to use
Handle errors in Clojure.

## Rules
1. Use ex-info with data and handle it where you can act.
2. Add context when you pass an error up.
3. Never swallow an error silently.
4. Show users a clear message and log the details.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
