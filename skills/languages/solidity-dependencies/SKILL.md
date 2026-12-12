---
name: solidity-dependencies
description: "Manage Solidity dependencies. Category: Language-specific practices."
---

# solidity-dependencies

## When to use
Manage Solidity dependencies.

## Rules
1. Manage dependencies with forge install with pinned commits.
2. Commit the lock file or pinned versions.
3. Audit with Slither and an independent audit in CI.
4. Remove unused packages and update on a schedule.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
