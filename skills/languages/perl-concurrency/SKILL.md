---
name: perl-concurrency
description: Run work in parallel in Perl. Category: Language-specific practices.
---

# perl-concurrency

## When to use
Run work in parallel in Perl.

## Rules
1. Use Parallel::ForkManager for processes.
2. Use an event loop for I/O.
3. Avoid shared state.
4. Handle child failures.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
