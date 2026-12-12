---
name: zig-dependencies
description: "Manage Zig dependencies. Category: Language-specific practices."
---

# zig-dependencies

## When to use
Manage Zig dependencies.

## Rules
1. Manage dependencies with build.zig.zon with hashes.
2. Commit the lock file or pinned versions.
3. Audit with dependency review in CI.
4. Remove unused packages and update on a schedule.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
