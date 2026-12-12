---
name: racket-dependencies
description: "Manage Racket dependencies. Category: Language-specific practices."
---

# racket-dependencies

## When to use
Manage Racket dependencies.

## Rules
1. Manage dependencies with raco pkg with pinned versions.
2. Commit the lock file or pinned versions.
3. Audit with a review of package advisories in CI.
4. Remove unused packages and update on a schedule.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
