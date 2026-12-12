---
name: haskell-tests
description: "Test Haskell code. Category: Language-specific practices."
---

# haskell-tests

## When to use
Test Haskell code.

## Rules
1. Use Hspec, Tasty or QuickCheck as the standard test runner.
2. Name tests after behavior and keep them independent.
3. Run the whole suite in CI on every change.
4. Cover errors and edge cases, not only the happy path.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
