---
name: c-dependencies
description: "Manage C dependencies. Category: Language-specific practices."
---

# c-dependencies

## When to use
Manage C dependencies.

## Rules
1. Manage dependencies with vendored sources or a package manager with pinned versions.
2. Commit the lock file or pinned versions.
3. Audit with a static analyzer and advisories in CI.
4. Remove unused packages and update on a schedule.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
