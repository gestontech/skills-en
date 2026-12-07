---
name: ocaml-concurrency
description: Use OCaml concurrency. Category: Language-specific practices.
---

# ocaml-concurrency

## When to use
Use OCaml concurrency.

## Rules
1. Use domains for parallelism on OCaml 5.
2. Use an I/O library such as Eio or Lwt.
3. Avoid shared mutable state.
4. Use atomics when needed.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
