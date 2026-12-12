---
name: crystal-dependencies
description: "Manage Crystal dependencies. Category: Language-specific practices."
---

# crystal-dependencies

## When to use
Manage Crystal dependencies.

## Rules
1. Manage dependencies with shards with shard.lock committed.
2. Commit the lock file or pinned versions.
3. Audit with a review of shard advisories in CI.
4. Remove unused packages and update on a schedule.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
