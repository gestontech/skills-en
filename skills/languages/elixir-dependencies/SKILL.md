---
name: elixir-dependencies
description: "Manage Elixir dependencies. Category: Language-specific practices."
---

# elixir-dependencies

## When to use
Manage Elixir dependencies.

## Rules
1. Manage dependencies with Mix with mix.lock committed.
2. Commit the lock file or pinned versions.
3. Audit with mix deps.audit in CI.
4. Remove unused packages and update on a schedule.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
