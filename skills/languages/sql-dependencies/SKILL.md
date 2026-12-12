---
name: sql-dependencies
description: "Manage SQL dependencies. Category: Language-specific practices."
---

# sql-dependencies

## When to use
Manage SQL dependencies.

## Rules
1. Manage dependencies with a migration tool and a pinned database version.
2. Commit the lock file or pinned versions.
3. Audit with extension and image version checks in CI.
4. Remove unused packages and update on a schedule.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
