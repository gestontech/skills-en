---
name: scala-security
description: "Avoid common Scala security traps. Category: Language-specific practices."
---

# scala-security

## When to use
Avoid common Scala security traps.

## Rules
1. Avoid unsafe deserialization and string-built queries.
2. Validate and encode all untrusted input.
3. Keep secrets out of the source code.
4. Run sbt-dependency-check and keep dependencies patched.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
