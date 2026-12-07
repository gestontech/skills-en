---
name: asm-concurrency
description: Handle concurrency at the hardware level. Category: Language-specific practices.
---

# asm-concurrency

## When to use
Handle concurrency at the hardware level.

## Rules
1. Use atomic instructions.
2. Use memory barriers where ordering matters.
3. Understand the memory model.
4. Avoid hand-rolled locks.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
