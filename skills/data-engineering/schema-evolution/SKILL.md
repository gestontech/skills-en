---
name: schema-evolution
description: "Change schemas without breaking readers. Category: Data engineering."
---

# schema-evolution

## When to use
Change schemas without breaking readers.

## Rules
1. Make changes backward compatible.
2. Add optional fields instead of changing types.
3. Version schemas.
4. Test readers against old and new data.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
