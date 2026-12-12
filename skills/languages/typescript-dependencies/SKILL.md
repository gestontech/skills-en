---
name: typescript-dependencies
description: "Manage TypeScript dependencies. Category: Language-specific practices."
---

# typescript-dependencies

## When to use
Manage TypeScript dependencies.

## Rules
1. Manage dependencies with npm or pnpm with a committed lock file.
2. Commit the lock file or pinned versions.
3. Audit with npm audit in CI.
4. Remove unused packages and update on a schedule.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
