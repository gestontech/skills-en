---
name: file-storage
description: "Store files properly. Category: Backend engineering."
---

# file-storage

## When to use
Store files properly.

## Rules
1. Store files in object storage, not the database.
2. Use random keys, never user filenames.
3. Serve private files with signed URLs.
4. Set size limits and lifecycle rules.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
