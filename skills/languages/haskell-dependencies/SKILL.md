---
name: haskell-dependencies
description: "Manage Haskell dependencies. Category: Language-specific practices."
---

# haskell-dependencies

## When to use
Manage Haskell dependencies.

## Rules
1. Manage dependencies with Cabal or Stack with a freeze file.
2. Commit the lock file or pinned versions.
3. Audit with cabal-audit or Hackage advisories in CI.
4. Remove unused packages and update on a schedule.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
