---
name: ruby-dependencies
description: "Manage Ruby dependencies. Category: Language-specific practices."
---

# ruby-dependencies

## When to use
Manage Ruby dependencies.

## Rules
1. Manage dependencies with Bundler with Gemfile.lock committed.
2. Commit the lock file or pinned versions.
3. Audit with bundler-audit in CI.
4. Remove unused packages and update on a schedule.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
