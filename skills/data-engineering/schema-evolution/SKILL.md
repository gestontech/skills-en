---
name: schema-evolution
description: Change schemas without breaking readers. Category: Data engineering.
---

# schema-evolution

## When to use
Change schemas without breaking readers.

## Rules
1. Add columns, do not rename.
2. Keep old fields during a transition.
3. Version data contracts.
4. Announce changes.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
