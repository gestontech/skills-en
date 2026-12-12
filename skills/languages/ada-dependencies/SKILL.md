---
name: ada-dependencies
description: "Manage Ada dependencies. Category: Language-specific practices."
---

# ada-dependencies

## When to use
Manage Ada dependencies.

## Rules
1. Manage dependencies with Alire with pinned crates.
2. Commit the lock file or pinned versions.
3. Audit with a review of crate advisories in CI.
4. Remove unused packages and update on a schedule.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
