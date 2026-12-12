---
name: csharp-dependencies
description: "Manage C# dependencies. Category: Language-specific practices."
---

# csharp-dependencies

## When to use
Manage C# dependencies.

## Rules
1. Manage dependencies with NuGet with lock files enabled.
2. Commit the lock file or pinned versions.
3. Audit with dotnet list package --vulnerable in CI.
4. Remove unused packages and update on a schedule.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
