---
name: solidity-concurrency
description: Handle ordering and reentrancy. Category: Language-specific practices.
---

# solidity-concurrency

## When to use
Handle ordering and reentrancy.

## Rules
1. Guard against reentrancy.
2. Assume transactions can be reordered.
3. Avoid relying on block timing for value.
4. Use commit-reveal when needed.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
