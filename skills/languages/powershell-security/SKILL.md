---
name: powershell-security
description: "Avoid common PowerShell security traps. Category: Language-specific practices."
---

# powershell-security

## When to use
Avoid common PowerShell security traps.

## Rules
1. Never use Invoke-Expression on input.
2. Validate and encode all untrusted input.
3. Keep secrets out of the source code.
4. Run dependency review and keep dependencies patched.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
