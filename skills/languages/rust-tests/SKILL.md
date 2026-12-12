---
name: rust-tests
description: "Test Rust code. Category: Language-specific practices."
---

# rust-tests

## When to use
Test Rust code.

## Rules
1. Use cargo test with unit and integration tests as the standard test runner.
2. Name tests after behavior and keep them independent.
3. Run the whole suite in CI on every change.
4. Cover errors and edge cases, not only the happy path.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
