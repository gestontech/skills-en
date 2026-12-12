---
name: go-dependencies
description: "Manage Go dependencies. Category: Language-specific practices."
---

# go-dependencies

## When to use
Manage Go dependencies.

## Rules
1. Manage dependencies with Go modules with go.sum committed.
2. Commit the lock file or pinned versions.
3. Audit with govulncheck in CI.
4. Remove unused packages and update on a schedule.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
