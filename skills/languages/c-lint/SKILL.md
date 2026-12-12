---
name: c-lint
description: "Lint and format C. Category: Language-specific practices."
---

# c-lint

## When to use
Lint and format C.

## Rules
1. Lint with clang-tidy and cppcheck.
2. Format with clang-format and never mix formatters.
3. Fail CI on lint and format errors.
4. Fix warnings instead of silencing them.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
