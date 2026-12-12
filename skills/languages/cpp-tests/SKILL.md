---
name: cpp-tests
description: "Test C++ code. Category: Language-specific practices."
---

# cpp-tests

## When to use
Test C++ code.

## Rules
1. Use GoogleTest or Catch2 as the standard test runner.
2. Name tests after behavior and keep them independent.
3. Run the whole suite in CI on every change.
4. Cover errors and edge cases, not only the happy path.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
