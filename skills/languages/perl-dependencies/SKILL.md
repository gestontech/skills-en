---
name: perl-dependencies
description: "Manage Perl dependencies. Category: Language-specific practices."
---

# perl-dependencies

## When to use
Manage Perl dependencies.

## Rules
1. Manage dependencies with cpanm with cpanfile.snapshot.
2. Commit the lock file or pinned versions.
3. Audit with cpan-audit in CI.
4. Remove unused packages and update on a schedule.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
