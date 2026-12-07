---
name: cpp-security
description: Avoid C++ memory bugs. Category: Language-specific practices.
---

# cpp-security

## When to use
Avoid C++ memory bugs.

## Rules
1. Prefer std::string and std::span over raw buffers.
2. Check bounds.
3. Enable stack protector and fortify options.
4. Fuzz parsers.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
