---
name: bash-concurrency
description: "Write safe concurrent Bash. Category: Language-specific practices."
---

# bash-concurrency

## When to use
Write safe concurrent Bash.

## Rules
1. Use background jobs with wait and traps for cleanup.
2. Use lock files and avoid races on temporary files.
3. Protect shared state or avoid sharing it.
4. Set timeouts and a way to cancel work.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
