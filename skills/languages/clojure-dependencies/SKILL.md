---
name: clojure-dependencies
description: "Manage Clojure dependencies. Category: Language-specific practices."
---

# clojure-dependencies

## When to use
Manage Clojure dependencies.

## Rules
1. Manage dependencies with deps.edn with pinned versions.
2. Commit the lock file or pinned versions.
3. Audit with antq and nvd-clojure in CI.
4. Remove unused packages and update on a schedule.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
