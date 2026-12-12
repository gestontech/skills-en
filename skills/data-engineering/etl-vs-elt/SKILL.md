---
name: etl-vs-elt
description: "Choose where to transform. Category: Data engineering."
---

# etl-vs-elt

## When to use
Choose where to transform.

## Rules
1. Load raw data first when the warehouse is strong.
2. Transform inside the warehouse with versioned code.
3. Use ETL when data must be cleaned or protected before loading.
4. Keep raw data for replays.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
