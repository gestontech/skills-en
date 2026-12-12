---
name: matlab-concurrency
description: "Write safe concurrent MATLAB. Category: Language-specific practices."
---

# matlab-concurrency

## When to use
Write safe concurrent MATLAB.

## Rules
1. Use parfor and parfeval where loops are independent.
2. Avoid shared state between workers.
3. Protect shared state or avoid sharing it.
4. Set timeouts and a way to cancel work.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
