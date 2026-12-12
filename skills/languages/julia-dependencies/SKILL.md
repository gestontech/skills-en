---
name: julia-dependencies
description: "Manage Julia dependencies. Category: Language-specific practices."
---

# julia-dependencies

## When to use
Manage Julia dependencies.

## Rules
1. Manage dependencies with Pkg with Manifest.toml committed.
2. Commit the lock file or pinned versions.
3. Audit with Pkg audit and advisories in CI.
4. Remove unused packages and update on a schedule.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
