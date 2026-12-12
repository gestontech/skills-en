---
name: ci-secrets-safety
description: "Protect secrets in pipelines. Category: Cybersecurity."
---

# ci-secrets-safety

## When to use
Protect secrets in pipelines.

## Rules
1. Use the CI secret store, never the repository.
2. Limit secrets to the jobs that need them.
3. Hide secrets from logs.
4. Do not expose them to untrusted pull requests.

## Go further
- [Checklist](CHECKLIST.md)
- [Example](EXAMPLE.md)
- [Evals](EVALS.md)
