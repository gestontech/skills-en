---
name: cpp-error-handling
description: Handle C++ errors. Category: Language-specific practices.
---

# cpp-error-handling

## When to use
Handle C++ errors.

## Rules
1. Use RAII for every resource.
2. Use exceptions or std::expected consistently.
3. Mark non-throwing functions noexcept.
4. Never ignore return codes.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
