---
name: partitioning-tables
description: "Split large tables. Category: Databases."
---

# partitioning-tables

## When to use
Split large tables.

## Rules
1. Partition by time or key.
2. Drop old partitions instead of deleting rows.
3. Include the partition key in queries.
4. Test maintenance.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
