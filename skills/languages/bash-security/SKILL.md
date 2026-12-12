---
name: bash-security
description: "Avoid common Bash security traps. Category: Language-specific practices."
---

# bash-security

## When to use
Avoid common Bash security traps.

## Rules
1. Quote every variable and never eval input.
2. Validate and encode all untrusted input.
3. Keep secrets out of the source code.
4. Run ShellCheck and tool version checks and keep dependencies patched.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
