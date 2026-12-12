---
name: solidity-concurrency
description: "Write safe concurrent Solidity. Category: Language-specific practices."
---

# solidity-concurrency

## When to use
Write safe concurrent Solidity.

## Rules
1. Follow checks-effects-interactions to resist reentrancy.
2. Run fuzz and invariant tests.
3. Protect shared state or avoid sharing it.
4. Set timeouts and a way to cancel work.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
