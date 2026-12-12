---
name: ocaml-tests
description: "Test OCaml code. Category: Language-specific practices."
---

# ocaml-tests

## When to use
Test OCaml code.

## Rules
1. Use Alcotest or OUnit as the standard test runner.
2. Name tests after behavior and keep them independent.
3. Run the whole suite in CI on every change.
4. Cover errors and edge cases, not only the happy path.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
