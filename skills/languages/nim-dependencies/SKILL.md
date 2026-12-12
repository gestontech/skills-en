---
name: nim-dependencies
description: "Manage Nim dependencies. Category: Language-specific practices."
---

# nim-dependencies

## When to use
Manage Nim dependencies.

## Rules
1. Manage dependencies with nimble with a lock file.
2. Commit the lock file or pinned versions.
3. Audit with nimble audit and advisories in CI.
4. Remove unused packages and update on a schedule.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
