---
name: zig-security
description: Avoid Zig memory bugs. Category: Language-specific practices.
---

# zig-security

## When to use
Avoid Zig memory bugs.

## Rules
1. Prefer ReleaseSafe for safety checks.
2. Use bounds-checked slices.
3. Never use undefined memory.
4. Fuzz parsers.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
