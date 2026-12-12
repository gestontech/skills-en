---
name: ocaml-dependencies
description: "Manage OCaml dependencies. Category: Language-specific practices."
---

# ocaml-dependencies

## When to use
Manage OCaml dependencies.

## Rules
1. Manage dependencies with opam with a lock file.
2. Commit the lock file or pinned versions.
3. Audit with opam-audit and advisories in CI.
4. Remove unused packages and update on a schedule.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
