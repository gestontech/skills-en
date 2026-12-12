---
name: ocaml-security
description: "Avoid common OCaml security traps. Category: Language-specific practices."
---

# ocaml-security

## When to use
Avoid common OCaml security traps.

## Rules
1. Validate input and avoid Obj.magic.
2. Validate and encode all untrusted input.
3. Keep secrets out of the source code.
4. Run opam-audit and advisories and keep dependencies patched.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
