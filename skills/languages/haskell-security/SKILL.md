---
name: haskell-security
description: "Avoid common Haskell security traps. Category: Language-specific practices."
---

# haskell-security

## When to use
Avoid common Haskell security traps.

## Rules
1. Avoid unsafePerformIO and validate input at the edge.
2. Validate and encode all untrusted input.
3. Keep secrets out of the source code.
4. Run cabal-audit or Hackage advisories and keep dependencies patched.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
