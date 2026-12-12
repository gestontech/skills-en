---
name: canary-releases
description: "Release to a few users first. Category: Cloud & infrastructure."
---

# canary-releases

## When to use
Release to a few users first.

## Rules
1. Send a small share of traffic to the new version.
2. Compare errors and latency with the old one.
3. Increase gradually.
4. Roll back automatically on bad signals.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
