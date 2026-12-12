---
name: python-dependencies
description: "Manage Python dependencies. Category: Language-specific practices."
---

# python-dependencies

## When to use
Manage Python dependencies.

## Rules
1. Manage dependencies with uv or pip-tools with a hashed lock file.
2. Commit the lock file or pinned versions.
3. Audit with pip-audit in CI.
4. Remove unused packages and update on a schedule.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
