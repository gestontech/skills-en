---
name: fortran-dependencies
description: "Manage Fortran dependencies. Category: Language-specific practices."
---

# fortran-dependencies

## When to use
Manage Fortran dependencies.

## Rules
1. Manage dependencies with fpm with pinned versions.
2. Commit the lock file or pinned versions.
3. Audit with a static analyzer and advisories in CI.
4. Remove unused packages and update on a schedule.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
