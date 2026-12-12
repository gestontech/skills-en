---
name: r-dependencies
description: "Manage R dependencies. Category: Language-specific practices."
---

# r-dependencies

## When to use
Manage R dependencies.

## Rules
1. Manage dependencies with renv with renv.lock committed.
2. Commit the lock file or pinned versions.
3. Audit with dependency review of package versions in CI.
4. Remove unused packages and update on a schedule.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
