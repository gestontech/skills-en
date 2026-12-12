---
name: perl-performance
description: "Speed up Perl code. Category: Language-specific practices."
---

# perl-performance

## When to use
Speed up Perl code.

## Rules
1. Profile with Devel::NYTProf before changing code.
2. Avoid needless copies and regex backtracking.
3. Change one thing and measure again.
4. Keep the benchmark in the repository.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
