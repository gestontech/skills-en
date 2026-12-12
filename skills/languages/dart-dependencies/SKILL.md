---
name: dart-dependencies
description: "Manage Dart dependencies. Category: Language-specific practices."
---

# dart-dependencies

## When to use
Manage Dart dependencies.

## Rules
1. Manage dependencies with pub with pubspec.lock committed.
2. Commit the lock file or pinned versions.
3. Audit with dart pub outdated and advisories in CI.
4. Remove unused packages and update on a schedule.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
