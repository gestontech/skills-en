---
name: rust-dependencies
description: "Manage Rust dependencies. Category: Language-specific practices."
---

# rust-dependencies

## When to use
Manage Rust dependencies.

## Rules
1. Manage dependencies with Cargo with Cargo.lock committed.
2. Commit the lock file or pinned versions.
3. Audit with cargo audit in CI.
4. Remove unused packages and update on a schedule.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
