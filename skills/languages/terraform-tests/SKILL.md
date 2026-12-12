---
name: terraform-tests
description: "Test Terraform code. Category: Language-specific practices."
---

# terraform-tests

## When to use
Test Terraform code.

## Rules
1. Use terraform validate and terraform test as the standard test runner.
2. Name tests after behavior and keep them independent.
3. Run the whole suite in CI on every change.
4. Cover errors and edge cases, not only the happy path.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
