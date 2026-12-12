---
name: php-dependencies
description: "Manage PHP dependencies. Category: Language-specific practices."
---

# php-dependencies

## When to use
Manage PHP dependencies.

## Rules
1. Manage dependencies with Composer with composer.lock committed.
2. Commit the lock file or pinned versions.
3. Audit with composer audit in CI.
4. Remove unused packages and update on a schedule.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
