---
name: powershell-dependencies
description: "Manage PowerShell dependencies. Category: Language-specific practices."
---

# powershell-dependencies

## When to use
Manage PowerShell dependencies.

## Rules
1. Manage dependencies with PSResourceGet with pinned module versions.
2. Commit the lock file or pinned versions.
3. Audit with dependency review in CI.
4. Remove unused packages and update on a schedule.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
