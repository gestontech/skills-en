---
name: common-lisp-dependencies
description: "Manage Common Lisp dependencies. Category: Language-specific practices."
---

# common-lisp-dependencies

## When to use
Manage Common Lisp dependencies.

## Rules
1. Manage dependencies with Quicklisp or Qlot with a lock file.
2. Commit the lock file or pinned versions.
3. Audit with a review of library advisories in CI.
4. Remove unused packages and update on a schedule.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
