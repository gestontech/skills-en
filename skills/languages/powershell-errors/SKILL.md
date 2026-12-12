---
name: powershell-errors
description: "Handle errors in PowerShell. Category: Language-specific practices."
---

# powershell-errors

## When to use
Handle errors in PowerShell.

## Rules
1. Use try and catch with -ErrorAction Stop.
2. Add context when you pass an error up.
3. Never swallow an error silently.
4. Show users a clear message and log the details.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
