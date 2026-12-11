---
name: read-write-splitting
description: "Split reads and writes carefully. Category: Databases."
---

# read-write-splitting

## When to use
Split reads and writes carefully.

## Rules
1. Route writes to the primary.
2. Send tolerant reads to replicas.
3. Handle lag in the UI.
4. Keep transactions on one node.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
