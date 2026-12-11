---
name: caching-layers
description: "Layer caches deliberately. Category: Software architecture."
---

# caching-layers

## When to use
Layer caches deliberately.

## Rules
1. Cache at the right level: client, CDN, app, database.
2. Define invalidation per layer.
3. Measure hit rates.
4. Avoid caching errors.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
