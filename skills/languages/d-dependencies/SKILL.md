---
name: d-dependencies
description: "Manage D dependencies. Category: Language-specific practices."
---

# d-dependencies

## When to use
Manage D dependencies.

## Rules
1. Manage dependencies with dub with dub.selections.json committed.
2. Commit the lock file or pinned versions.
3. Audit with a review of package advisories in CI.
4. Remove unused packages and update on a schedule.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
