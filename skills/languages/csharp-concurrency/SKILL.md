---
name: csharp-concurrency
description: Write correct async C#. Category: Language-specific practices.
---

# csharp-concurrency

## When to use
Write correct async C#.

## Rules
1. Use async all the way.
2. Never block with Result or Wait.
3. Pass CancellationToken.
4. Use ConfigureAwait false in libraries.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
