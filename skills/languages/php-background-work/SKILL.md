---
name: php-background-work
description: Do slow work outside requests. Category: Language-specific practices.
---

# php-background-work

## When to use
Do slow work outside requests.

## Rules
1. Queue slow tasks.
2. Keep requests short.
3. Make jobs idempotent.
4. Use cache locks for shared resources.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
