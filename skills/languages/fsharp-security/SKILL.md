---
name: fsharp-security
description: "Avoid common F# security traps. Category: Language-specific practices."
---

# fsharp-security

## When to use
Avoid common F# security traps.

## Rules
1. Use parameterized queries and validate input.
2. Validate and encode all untrusted input.
3. Keep secrets out of the source code.
4. Run dotnet list package --vulnerable and keep dependencies patched.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
