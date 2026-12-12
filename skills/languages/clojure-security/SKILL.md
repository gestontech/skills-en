---
name: clojure-security
description: "Avoid common Clojure security traps. Category: Language-specific practices."
---

# clojure-security

## When to use
Avoid common Clojure security traps.

## Rules
1. Never read-string untrusted data.
2. Validate and encode all untrusted input.
3. Keep secrets out of the source code.
4. Run antq and nvd-clojure and keep dependencies patched.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
