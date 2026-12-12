---
name: scala-dependencies
description: "Manage Scala dependencies. Category: Language-specific practices."
---

# scala-dependencies

## When to use
Manage Scala dependencies.

## Rules
1. Manage dependencies with sbt with dependency locking.
2. Commit the lock file or pinned versions.
3. Audit with sbt-dependency-check in CI.
4. Remove unused packages and update on a schedule.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
