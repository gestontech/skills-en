---
name: ocaml-errors
description: "Handle errors in OCaml. Category: Language-specific practices."
---

# ocaml-errors

## When to use
Handle errors in OCaml.

## Rules
1. Use result and option types and avoid exceptions for control flow.
2. Add context when you pass an error up.
3. Never swallow an error silently.
4. Show users a clear message and log the details.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
