---
name: csv-handling
description: "Handle CSV files without bugs. Category: Data & analytics."
---

# csv-handling

## When to use
Handle CSV files without bugs.

## Rules
1. Use a real CSV parser, not split on commas.
2. Set the encoding and delimiter explicitly.
3. Validate the header and each row.
4. Report bad rows instead of dropping them.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
