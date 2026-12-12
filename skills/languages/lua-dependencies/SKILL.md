---
name: lua-dependencies
description: "Manage Lua dependencies. Category: Language-specific practices."
---

# lua-dependencies

## When to use
Manage Lua dependencies.

## Rules
1. Manage dependencies with LuaRocks with a lock file.
2. Commit the lock file or pinned versions.
3. Audit with dependency review in CI.
4. Remove unused packages and update on a schedule.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
