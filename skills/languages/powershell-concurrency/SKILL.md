---
name: powershell-concurrency
description: "Write safe concurrent PowerShell. Category: Language-specific practices."
---

# powershell-concurrency

## When to use
Write safe concurrent PowerShell.

## Rules
1. Use jobs and ForEach-Object -Parallel carefully.
2. Avoid shared variables between runspaces.
3. Protect shared state or avoid sharing it.
4. Set timeouts and a way to cancel work.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
