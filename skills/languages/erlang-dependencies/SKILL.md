---
name: erlang-dependencies
description: "Manage Erlang dependencies. Category: Language-specific practices."
---

# erlang-dependencies

## When to use
Manage Erlang dependencies.

## Rules
1. Manage dependencies with rebar3 with rebar.lock committed.
2. Commit the lock file or pinned versions.
3. Audit with rebar3 audit and advisories in CI.
4. Remove unused packages and update on a schedule.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
