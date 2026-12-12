---
name: solidity-performance
description: "Speed up Solidity code. Category: Language-specific practices."
---

# solidity-performance

## When to use
Speed up Solidity code.

## Rules
1. Profile with forge snapshot and gas reports before changing code.
2. Pack storage and avoid unbounded loops.
3. Change one thing and measure again.
4. Keep the benchmark in the repository.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
